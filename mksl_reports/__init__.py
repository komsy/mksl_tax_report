__version__ = "0.0.1"


def check_app_permission():
	"""Show Mksl Reports on the apps screen for users who can open its reports."""
	import frappe

	if frappe.session.user == "Administrator":
		return True

	for report in (
		"Mksl Sales Tax Report",
		"Mksl Purchase Tax Report",
		"Mksl Withholding Tax Report",
		"Mksl Stock Price Report",
	):
		if frappe.db.exists("Report", report) and frappe.get_cached_doc("Report", report).is_permitted():
			return True
	return False
