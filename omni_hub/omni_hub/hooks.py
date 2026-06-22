app_name = "omni_hub"
app_title = "Omnichannel Hub"
app_publisher = "Akshay"
app_description = "The Omnichannel E-commerce & Marketing Hub"
app_email = "akshay@example.com"
app_license = "mit"

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/omni_hub/css/omni_hub.css"
# app_include_js = "/assets/omni_hub/js/omni_hub.js"

# include js, css files in header of web template
# web_include_css = "/assets/omni_hub/css/omni_hub.css"
# web_include_js = "/assets/omni_hub/js/omni_hub.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "omni_hub/public/scss/website"

# include js, css files in header of web form
# webform_include_js = {"doctype": "public/js/doctype.js"}
# webform_include_css = {"doctype": "public/css/doctype.css"}

# include js in page
# page_js = {"page" : "public/js/file.js"}

# include js in doctype views
# doctype_js = {"doctype" : "public/js/doctype.js"}
# doctype_list_js = {"doctype" : "public/js/doctype_list.js"}
# doctype_tree_js = {"doctype" : "public/js/doctype_tree.js"}
# doctype_calendar_js = {"doctype" : "public/js/doctype_calendar.js"}

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# website user home page (by Role)
# role_home_page = {
#	"Role": "home_page"
# }

# Generators
# ----------

# automatically create page for each record of this doctype
# website_generators = ["Web Page"]

# Jinja
# ----------

# add methods and filters to jinja environment
# jinja = {
#	"methods": "omni_hub.utils.jinja_methods",
#	"filters": "omni_hub.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "omni_hub.install.before_install"
# after_install = "omni_hub.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "omni_hub.uninstall.before_uninstall"
# after_uninstall = "omni_hub.uninstall.after_uninstall"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "omni_hub.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
#	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
# has_permission = {
#	"Event": "frappe.desk.doctype.event.event.has_permission",
# }

# DocType Class
# ---------------
# Override standard doctype classes

# override_doctype_class = {
#	"ToDo": "custom_app.overrides.CustomToDo"
# }

# Document Events
# ---------------
# Hook on document methods and events

doc_events = {
    "Sales Order": {
        "on_submit": "omni_hub.api.shopify_sync.create_fulfillment"
    },
    "Item": {
        "on_update": "omni_hub.api.shopify_sync.update_inventory"
    }
}

# Scheduled Tasks
# ---------------

scheduler_events = {
    "daily": [
        "omni_hub.api.meta_ads.fetch_daily_spend"
    ],
    "hourly": [
        "omni_hub.api.shopify_sync.sync_orders"
    ]
}

# Testing
# -------

# before_tests = "omni_hub.install.before_tests"

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
#	"frappe.desk.doctype.event.event.get_events": "omni_hub.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
#	"Task": "omni_hub.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
# before_request = ["omni_hub.utils.before_request"]
# after_request = ["omni_hub.utils.after_request"]

# Job Events
# ----------
# before_job = ["omni_hub.utils.before_job"]
# after_job = ["omni_hub.utils.after_job"]

# User Data Protection
# --------------------

# user_data_fields = [
#	{
#		"doctype": "{doctype_1}",
#		"filter_by": "{filter_by}",
#		"redact_fields": ["{field_1}", "{field_2}"],
#		"partial": 1,
#	},
#	{
#		"doctype": "{doctype_2}",
#		"filter_by": "{filter_by}",
#		"partial": 1,
#	},
#	{
#		"doctype": "{doctype_3}",
#		"strict": False,
#	},
#	{
#		"doctype": "{doctype_4}"
#	}
# ]

# Authentication and authorization
# --------------------------------

# auth_hooks = [
#	"omni_hub.auth.validate"
# ]
