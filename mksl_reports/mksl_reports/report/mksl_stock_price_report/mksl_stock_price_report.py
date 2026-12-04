# Copyright (c) 2026, Mksl and contributors
# For license information, please see license.txt

"""Stock with prices: available qty, cost, buying/selling price, markup and sales per item.

All price list rates on this site include VAT, and so do invoice rates, so markup compares
buying and selling price directly. Prices are converted to the item's stock UOM.
"""

import frappe
from frappe import _
from frappe.query_builder.functions import Max, Min, Sum
from frappe.utils import flt, getdate, nowdate


def execute(filters=None):
	filters = frappe._dict(filters or {})
	if filters.from_date and filters.to_date and getdate(filters.from_date) > getdate(filters.to_date):
		frappe.throw(_("From Date must be before To Date"))

	warehouses = get_warehouses(filters)
	items = get_items(filters)
	if not items:
		return get_columns(filters), []

	item_codes = list(items)
	stock = get_stock(item_codes, warehouses)
	buying = get_prices(item_codes, filters.buying_price_list)
	selling = get_prices(item_codes, filters.selling_price_list)
	sales = get_sales(item_codes, warehouses, filters)

	data = []
	for code, item in items.items():
		st = stock.get(code, {})
		qty = flt(st.get("actual_qty"))
		sold = sales.get(code, {})

		if not filters.show_zero_stock and qty == 0 and not sold:
			continue

		buy = buying.get(code, {})
		sell = selling.get(code, {})
		buy_rate = flt(buy.get("rate")) or flt(item.last_purchase_rate)
		sell_rate = flt(sell.get("rate"))
		markup_amount = sell_rate - buy_rate if (sell_rate and buy_rate) else None

		data.append(
			{
				"item_code": code,
				"item_name": item.item_name,
				"item_group": item.item_group,
				"stock_uom": item.stock_uom,
				"actual_qty": qty,
				"reserved_qty": flt(st.get("reserved_qty")),
				"free_qty": qty - flt(st.get("reserved_qty")),
				"valuation_rate": flt(st.get("stock_value")) / qty if qty else flt(st.get("valuation_rate")),
				"stock_value": flt(st.get("stock_value")),
				"last_purchase_rate": flt(item.last_purchase_rate),
				"buying_rate": buy_rate,
				"selling_rate": sell_rate,
				"min_rate": flt(sell.get("min_rate")),
				"markup_amount": markup_amount,
				"markup_pct": markup_amount / buy_rate * 100 if markup_amount is not None else None,
				"margin_pct": markup_amount / sell_rate * 100 if markup_amount is not None else None,
				"value_at_selling": qty * sell_rate,
				"qty_sold": flt(sold.get("qty_sold")),
				"sales_amount": flt(sold.get("sales_amount")),
				"highest_rate": flt(sold.get("highest_rate")),
				"lowest_rate": flt(sold.get("lowest_rate")),
				"avg_rate": flt(sold.get("sales_amount")) / flt(sold.get("qty_sold"))
				if flt(sold.get("qty_sold"))
				else 0,
				"last_sold_on": sold.get("last_sold_on"),
			}
		)

	# best sellers first, then most stock
	data.sort(key=lambda r: (-r["qty_sold"], -r["actual_qty"], r["item_code"]))
	for rank, row in enumerate(data, 1):
		row["rank"] = rank if row["qty_sold"] else None

	return get_columns(filters), data, None, get_chart(data)


def get_warehouses(filters):
	"""Leaf warehouses of the company, or the chosen warehouse and its children."""
	wh_filters = {"is_group": 0, "company": filters.company}
	if filters.warehouse:
		lft, rgt = frappe.db.get_value("Warehouse", filters.warehouse, ["lft", "rgt"])
		wh_filters.update({"lft": (">=", lft), "rgt": ("<=", rgt)})
	return frappe.get_all("Warehouse", filters=wh_filters, pluck="name") or [""]


def get_items(filters):
	item_filters = {"disabled": 0, "is_stock_item": 1}
	if filters.item_code:
		item_filters["name"] = filters.item_code
	if filters.item_group:
		lft, rgt = frappe.db.get_value("Item Group", filters.item_group, ["lft", "rgt"])
		groups = frappe.get_all(
			"Item Group", filters={"lft": (">=", lft), "rgt": ("<=", rgt)}, pluck="name"
		)
		item_filters["item_group"] = ("in", groups)

	items = frappe.get_all(
		"Item",
		filters=item_filters,
		fields=["name", "item_name", "item_group", "stock_uom", "last_purchase_rate"],
		order_by="name",
	)
	return {d.name: d for d in items}


def get_stock(item_codes, warehouses):
	rows = frappe.get_all(
		"Bin",
		filters={"item_code": ("in", item_codes), "warehouse": ("in", warehouses)},
		fields=["item_code", "actual_qty", "reserved_qty", "stock_value", "valuation_rate"],
	)
	out = {}
	for r in rows:
		s = out.setdefault(
			r.item_code, {"actual_qty": 0, "reserved_qty": 0, "stock_value": 0, "valuation_rate": 0}
		)
		s["actual_qty"] += flt(r.actual_qty)
		s["reserved_qty"] += flt(r.reserved_qty)
		s["stock_value"] += flt(r.stock_value)
		s["valuation_rate"] = s["valuation_rate"] or flt(r.valuation_rate)
	return out


def get_prices(item_codes, price_list):
	"""Price valid today per item, converted to the stock UOM. Latest valid_from wins."""
	if not price_list:
		return {}

	today = getdate(nowdate())
	ip = frappe.qb.DocType("Item Price")
	item = frappe.qb.DocType("Item")
	ucd = frappe.qb.DocType("UOM Conversion Detail")
	query = (
		frappe.qb.from_(ip)
		.join(item)
		.on(item.name == ip.item_code)
		.left_join(ucd)
		.on((ucd.parent == ip.item_code) & (ucd.uom == ip.uom) & (ucd.parenttype == "Item"))
		.select(
			ip.item_code,
			ip.price_list_rate,
			ip.uom,
			ip.valid_from,
			ip.valid_upto,
			ip.modified,
			item.stock_uom,
			ucd.conversion_factor,
		)
		.where((ip.price_list == price_list) & ip.item_code.isin(item_codes))
	)
	if frappe.db.has_column("Item Price", "custom_min_rate"):
		query = query.select(ip.custom_min_rate.as_("min_rate"))

	out = {}
	for r in query.run(as_dict=True):
		if r.valid_from and getdate(r.valid_from) > today:
			continue
		if r.valid_upto and getdate(r.valid_upto) < today:
			continue

		key = (getdate(r.valid_from) if r.valid_from else getdate("1900-01-01"), r.modified)
		current = out.get(r.item_code)
		if current and current["_key"] >= key:
			continue

		# price per stock UOM (e.g. a price per BAG of 50 Kg becomes a price per Kg)
		cf = 1 if (not r.uom or r.uom == r.stock_uom) else (flt(r.conversion_factor) or 1)
		out[r.item_code] = {
			"_key": key,
			"rate": flt(r.price_list_rate) / cf,
			"min_rate": flt(r.get("min_rate")) / cf,
		}
	return out


def get_sales(item_codes, warehouses, filters):
	"""Submitted, non-return Sales Invoices in the period. Rates per stock UOM."""
	si = frappe.qb.DocType("Sales Invoice")
	sii = frappe.qb.DocType("Sales Invoice Item")
	rate = sii.base_rate / sii.conversion_factor
	query = (
		frappe.qb.from_(sii)
		.join(si)
		.on(si.name == sii.parent)
		.select(
			sii.item_code,
			Sum(sii.stock_qty).as_("qty_sold"),
			Sum(sii.base_amount).as_("sales_amount"),
			Max(rate).as_("highest_rate"),
			Min(rate).as_("lowest_rate"),
			Max(si.posting_date).as_("last_sold_on"),
		)
		.where(
			(si.docstatus == 1)
			& (si.is_return == 0)
			& (si.company == filters.company)
			& sii.item_code.isin(item_codes)
			& sii.warehouse.isin(warehouses)
		)
		.groupby(sii.item_code)
	)
	if filters.from_date:
		query = query.where(si.posting_date >= filters.from_date)
	if filters.to_date:
		query = query.where(si.posting_date <= filters.to_date)

	return {r.item_code: r for r in query.run(as_dict=True)}


def get_chart(data):
	top = [r for r in data if r["qty_sold"]][:10]
	if not top:
		return None
	return {
		"data": {
			"labels": [r["item_name"] or r["item_code"] for r in top],
			"datasets": [{"name": _("Qty Sold"), "values": [r["qty_sold"] for r in top]}],
		},
		"type": "bar",
		"title": _("Top 10 Best Selling Items"),
	}


def get_columns(filters):
	def col(label, fieldname, fieldtype="Currency", width=110, options=None):
		c = {"label": _(label), "fieldname": fieldname, "fieldtype": fieldtype, "width": width}
		if options:
			c["options"] = options
		return c

	return [
		col("Rank", "rank", "Int", 60),
		col("Item Code", "item_code", "Link", 130, "Item"),
		col("Item Name", "item_name", "Data", 200),
		col("Item Group", "item_group", "Link", 110, "Item Group"),
		col("UOM", "stock_uom", "Link", 70, "UOM"),
		col("Available Qty", "actual_qty", "Float", 100),
		col("Reserved Qty", "reserved_qty", "Float", 95),
		col("Free Qty", "free_qty", "Float", 90),
		col("Valuation Rate (ex VAT)", "valuation_rate"),
		col("Stock Value (ex VAT)", "stock_value", width=120),
		col("Last Purchase Rate", "last_purchase_rate"),
		col("Buying Price", "buying_rate"),
		col("Selling Price", "selling_rate"),
		col("Min Selling Rate", "min_rate"),
		col("Markup", "markup_amount", width=100),
		col("Markup %", "markup_pct", "Percent", 85),
		col("Margin %", "margin_pct", "Percent", 85),
		col("Stock Value at Selling Price", "value_at_selling", width=130),
		col("Qty Sold", "qty_sold", "Float", 90),
		col("Sales Amount", "sales_amount", width=120),
		col("Highest Selling Rate", "highest_rate"),
		col("Lowest Selling Rate", "lowest_rate"),
		col("Average Selling Rate", "avg_rate"),
		col("Last Sold On", "last_sold_on", "Date", 100),
	]
