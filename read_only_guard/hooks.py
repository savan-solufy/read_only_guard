app_name = "read_only_guard"
app_title = "Read Only Guard"
app_publisher = "Savan Pate"
app_description = "Enforce full-system read-only access for selected ERPNext users across standard and custom DocTypes."
app_email = "savan.p.solufy@solufy.com"
app_license = "mit"
required_apps = ["frappe"]

# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "read_only_guard",
# 		"logo": "/assets/read_only_guard/logo.png",
# 		"title": "Read Only Guard",
# 		"route": "/read_only_guard",
# 		"has_permission": "read_only_guard.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/read_only_guard/css/read_only_guard.css"
# app_include_js = "/assets/read_only_guard/js/read_only_guard.js"

# include js, css files in header of web template
# web_include_css = "/assets/read_only_guard/css/read_only_guard.css"
# web_include_js = "/assets/read_only_guard/js/read_only_guard.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "read_only_guard/public/scss/website"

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

# Svg Icons
# ------------------
# include app icons in desk
# app_include_icons = "read_only_guard/public/icons.svg"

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
# 	"methods": "read_only_guard.utils.jinja_methods",
# 	"filters": "read_only_guard.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "read_only_guard.install.before_install"
after_install = "read_only_guard.install.after_install"
after_migrate = "read_only_guard.install.after_migrate"

# Uninstallation
# ------------

# before_uninstall = "read_only_guard.uninstall.before_uninstall"
# after_uninstall = "read_only_guard.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "read_only_guard.utils.before_app_install"
# after_app_install = "read_only_guard.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "read_only_guard.utils.before_app_uninstall"
# after_app_uninstall = "read_only_guard.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "read_only_guard.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "read_only_guard.notifications.get_notification_config"

# Permissions
# -----------
# Permissions evaluated in scripted ways

# permission_query_conditions = {
# 	"Event": "frappe.desk.doctype.event.event.get_permission_query_conditions",
# }
#
has_permission = {
	"*": "read_only_guard.access.has_permission",
}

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
# 		"read_only_guard.tasks.all"
# 	],
# 	"daily": [
# 		"read_only_guard.tasks.daily"
# 	],
# 	"hourly": [
# 		"read_only_guard.tasks.hourly"
# 	],
# 	"weekly": [
# 		"read_only_guard.tasks.weekly"
# 	],
# 	"monthly": [
# 		"read_only_guard.tasks.monthly"
# 	],
# }

# Testing
# -------

# before_tests = "read_only_guard.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "read_only_guard.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "read_only_guard.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "read_only_guard.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
before_request = ["read_only_guard.access.apply_user_read_only_mode"]
# after_request = ["read_only_guard.utils.after_request"]

# Job Events
# ----------
# before_job = ["read_only_guard.utils.before_job"]
# after_job = ["read_only_guard.utils.after_job"]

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
# 	"read_only_guard.auth.validate"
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
