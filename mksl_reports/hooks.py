app_name = "mksl_reports"
app_title = "Mksl Reports"
app_publisher = "Mksl"
app_description = "Custom tax and stock reports"
app_email = "admin@mksl.com"
app_license = "mit"

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
add_to_apps_screen = [
	{
		"name": "mksl_reports",
		"logo": "/assets/mksl_reports/images/mksl_reports.svg",
		"title": "Mksl Reports",
		"route": "/desk/mksl-reports",
		"has_permission": "mksl_reports.check_app_permission",
	}
]

# The dock, the rail down the left of the desk, is a document rather than a hook. Author it in
# Manage Dock on a developer-mode site and press Export to App, and it is written to
# `mksl_reports/dock/mksl_reports/mksl_reports.json` for git to carry. An app that ships none has no
# rail: its sidebar gets a switcher in the header instead.
#
# A companion app, one that extends a host app rather than standing on its own, says so with
# `mount_on` on that same record, and its entries are appended to the host's rail. Mounting keeps
# the companion off the apps screen, so it takes precedence over any add_to_apps_screen above.

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/mksl_reports/css/mksl_reports.css"
# app_include_js = "/assets/mksl_reports/js/mksl_reports.js"

# include js, css files in header of web template
# web_include_css = "/assets/mksl_reports/css/mksl_reports.css"
# web_include_js = "/assets/mksl_reports/js/mksl_reports.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "mksl_reports/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_kanban_js = {"doctype" : "public/js/doctype_kanban.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "mksl_reports/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
# 	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# automatically load and sync documents of this doctype from downstream apps
# importable_doctypes = [doctype_1]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
# 	"methods": "mksl_reports.utils.jinja_methods",
# 	"filters": "mksl_reports.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "mksl_reports.install.before_install"
# after_install = "mksl_reports.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "mksl_reports.uninstall.before_uninstall"
# after_uninstall = "mksl_reports.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "mksl_reports.utils.before_app_install"
# after_app_install = "mksl_reports.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "mksl_reports.utils.before_app_uninstall"
# after_app_uninstall = "mksl_reports.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "mksl_reports.build.after_build"

# To hook into the build process of other apps
# The list of apps being built is passed as an argument

# after_app_build = "mksl_reports.build.after_app_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "mksl_reports.notifications.get_notification_config"

# Awesome Bar
# -----------
# Extra search results: list of dicts with label, description, route, index.
# route: ["List", "ToDo"], "/desk/docs/some/page", or "https://example.com"
# awesomebar_search = ["mksl_reports.search.awesomebar_results"]

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
# 	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# Document Events
# ---------------
# Hook on document methods and events

# doc_events = {
# 	"*": {
# 		"on_update": "method",
# 		"on_cancel": "method",
# 		"on_trash": "method"
# 	}
# }

# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"mksl_reports.tasks.all"
# 	],
# 	"daily": [
# 		"mksl_reports.tasks.daily"
# 	],
# 	"hourly": [
# 		"mksl_reports.tasks.hourly"
# 	],
# 	"weekly": [
# 		"mksl_reports.tasks.weekly"
# 	],
# 	"monthly": [
# 		"mksl_reports.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "mksl_reports.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "mksl_reports.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "mksl_reports.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "mksl_reports.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["mksl_reports.utils.before_request"]
# after_request = ["mksl_reports.utils.after_request"]

# Job Events
# ----------
# before_job = ["mksl_reports.utils.before_job"]
# after_job = ["mksl_reports.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
# 	{
# 		"doctype": "{doctype_1}",
# 		"filter_by": "{filter_by}",
# 		"redact_fields": ["{field_1}", "{field_2}"],
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_2}",
# 		"filter_by": "{filter_by}",
# 		"partial": 1,
# 	},
# 	{
# 		"doctype": "{doctype_3}",
# 		"strict": False,
# 	},
# 	{
# 		"doctype": "{doctype_4}"
# 	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
# 	"mksl_reports.auth.validate"
# ]

# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

# default_log_clearing_doctypes = {
# 	"Logging DocType Name": 30  # days to retain logs
# }

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []


# Fixtures: customizations made in the UI, saved as files so they can be reused on another system
# -----------------------------------------------------------------------------------------------
# Full instructions: README.md, section "UI customizations (site fixtures)".
#
# Frappe auto-imports every .json in mksl_reports/fixtures/ on every site that has this app, on
# install and on each migrate. To keep these per site, they are NOT kept there: after exporting
# they are moved to mksl_reports/site_fixtures/<site>/, which Frappe never imports by itself, and are
# imported only where wanted. (mksl_reports/fixtures/ is in .gitignore so a forgotten move can't
# spread them to other servers.)
#
# Export (this list decides WHAT is exported):
#     bench --site sahjanand.local export-fixtures --app mksl_reports
#     rm -rf apps/mksl_reports/mksl_reports/site_fixtures/sahjanand
#     mv apps/mksl_reports/mksl_reports/fixtures apps/mksl_reports/mksl_reports/site_fixtures/sahjanand
# Import on the chosen site only:
#     bench --site <site> import-doc apps/mksl_reports/mksl_reports/site_fixtures/sahjanand
#     bench --site <site> clear-cache
#
# Filters keep out what ERPNext/HRMS created at install time (owned by "Administrator"); only
# things made by a real user in the UI are exported. Customizations of eTims doctypes are left to
# mtl_tims, because importing them on a site without mtl_tims would fail.
#
# Before importing on another system, note:
#   - Accounts, companies, warehouses, naming series etc. that scripts and print formats refer to
#     (e.g. "VAT - SSL") must exist there.
#   - Server Scripts need `bench set-config -g server_script_enabled 1` on that server.
#   - "Limit no of Users" (Server Script) is specific to this client; drop it if not wanted there.
#   - Custom DocPerm: when a doctype has any custom permission rows, they REPLACE its standard
#     permissions, so the full set for each doctype listed is exported. To add another doctype,
#     add it to the list after changing its permissions in Role Permission Manager.

fixtures = [
	# Fields added to forms (Customize Form / Custom Field)
	{"dt": "Custom Field", "filters": [["module", "is", "not set"], ["owner", "!=", "Administrator"]]},
	# Label / hidden / mandatory / default / field order changes (Customize Form)
	{"dt": "Property Setter", "filters": [["module", "is", "not set"], ["owner", "!=", "Administrator"]]},
	# Form JavaScript (Client Script) and Python (Server Script)
	{"dt": "Client Script", "filters": [["owner", "!=", "Administrator"]]},
	{"dt": "Server Script", "filters": [["owner", "!=", "Administrator"]]},
	# Print layouts and letter heads
	{"dt": "Print Format", "filters": [["standard", "=", "No"], ["owner", "!=", "Administrator"]]},
	{"dt": "Letter Head", "filters": [["name", "in", ["Company Letterhead", "Company Letterhead - Grey"]]]},
	# Permissions changed in Role Permission Manager (all rows of each listed doctype)
	{
		"dt": "Custom DocPerm",
		"filters": [
			[
				"parent",
				"in",
				[
					"Bank",
					"Bank Account",
					"Bank Account Type",
					"Customer",
					"Purchase Invoice",
					"Sales Taxes and Charges Template",
				],
			]
		],
	},
	# Nothing of these exists yet; uncomment when you create some in the UI:
	# {"dt": "Role", "filters": [["is_custom", "=", 1], ["owner", "!=", "Administrator"]]},
	# {"dt": "Workflow", "filters": [["owner", "!=", "Administrator"]]},
	# "Workflow State",
	# "Workflow Action Master",
	# {"dt": "Report", "filters": [["is_standard", "=", "No"], ["owner", "!=", "Administrator"]]},
	# {"dt": "Notification", "filters": [["is_standard", "=", 0], ["owner", "!=", "Administrator"]]},
]
