// Copyright (c) 2026, Mksl and contributors
// For license information, please see license.txt

// Price lists used for each branch warehouse (same mapping as the Profit Calculation scripts).
// Add new branches here.
const MKSL_WAREHOUSE_PRICE_LISTS = {
	"Kisumu - SSL": { buying: "Standard Buying KSM", selling: "Standard Selling KSM" },
	"Kakamega - SSL": { buying: "Standard Buying KK", selling: "Standard Selling KK" },
};

frappe.query_reports["Mksl Stock Price Report"] = {
	filters: [
		{
			fieldname: "company",
			label: __("Company"),
			fieldtype: "Link",
			options: "Company",
			default: frappe.defaults.get_default("company"),
			reqd: 1,
		},
		{
			fieldname: "warehouse",
			label: __("Warehouse"),
			fieldtype: "Link",
			options: "Warehouse",
			get_query: () => ({
				filters: { company: frappe.query_report.get_filter_value("company") },
			}),
			on_change: () => {
				const wh = frappe.query_report.get_filter_value("warehouse");
				const lists = MKSL_WAREHOUSE_PRICE_LISTS[wh];
				if (lists) {
					frappe.query_report.set_filter_value({
						buying_price_list: lists.buying,
						selling_price_list: lists.selling,
					});
				} else {
					frappe.query_report.refresh();
				}
			},
		},
		{
			fieldname: "item_group",
			label: __("Item Group"),
			fieldtype: "Link",
			options: "Item Group",
		},
		{
			fieldname: "item_code",
			label: __("Item"),
			fieldtype: "Link",
			options: "Item",
		},
		{
			fieldname: "buying_price_list",
			label: __("Buying Price List"),
			fieldtype: "Link",
			options: "Price List",
			default: "Standard Buying KSM",
			get_query: () => ({ filters: { buying: 1 } }),
		},
		{
			fieldname: "selling_price_list",
			label: __("Selling Price List"),
			fieldtype: "Link",
			options: "Price List",
			default: "Standard Selling KSM",
			get_query: () => ({ filters: { selling: 1 } }),
		},
		{
			fieldname: "from_date",
			label: __("Sales From"),
			fieldtype: "Date",
			default: frappe.datetime.add_months(frappe.datetime.get_today(), -3),
		},
		{
			fieldname: "to_date",
			label: __("Sales To"),
			fieldtype: "Date",
			default: frappe.datetime.get_today(),
		},
		{
			fieldname: "show_zero_stock",
			label: __("Include Items With No Stock or Sales"),
			fieldtype: "Check",
			default: 0,
		},
	],

	formatter(value, row, column, data, default_formatter) {
		value = default_formatter(value, row, column, data);
		if (!data) return value;

		// loss-making or no markup
		if (["markup_amount", "markup_pct", "margin_pct"].includes(column.fieldname)
			&& data.markup_amount !== null && data.markup_amount <= 0) {
			return `<span style="color: var(--red-600); font-weight: 600">${value}</span>`;
		}
		// selling price list rate below the minimum allowed rate
		if (column.fieldname === "selling_rate" && data.min_rate && data.selling_rate < data.min_rate) {
			return `<span style="color: var(--red-600); font-weight: 600">${value}</span>`;
		}
		// someone sold below the minimum rate in the period
		if (column.fieldname === "lowest_rate" && data.min_rate && data.lowest_rate
			&& data.lowest_rate < data.min_rate) {
			return `<span style="color: var(--orange-600); font-weight: 600">${value}</span>`;
		}
		// out of stock or low stock
		if (column.fieldname === "actual_qty" && data.actual_qty <= 0) {
			return `<span style="color: var(--red-600)">${value}</span>`;
		}
		return value;
	},
};
