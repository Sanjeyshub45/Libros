app_name = "libros"
app_title = "Libros"
app_publisher = "Sanjey S"
app_description = " Library Menagement System"
app_email = "sanjudote45@gmail.com"
app_license = "mit"


#custom  js,css injection in desk:---place in public/ with format of (<filename>.bundle.js )
# app_include_js =["custom_desk.bundle.js","custom.bundle.js"] 
# app_include_css = "custom.bundle.css"


#custom  js,css injection in web:---place in public/ with format of (<filename>.bundle.js )
# web_include_js = "custom_web.bundle.js"
# web_include_css = "custom_web.bundle.css"


#custom  js,css injection in webforms:---place in public/ with format of (<filename>.bundle.js ) also have to create .css file inside webform/ to activate css.
# webform_include_js = {
#     "Book":"public/js/custom_webform.bundle.js"
# }
# webform_include_css = {
#     "Book":"public/css/custom_webform.bundle.css"
# }

#cutom js injection in page created in page doctype .no css for this
# page_js = {
#     "demo-page":"public/js/custom_page.bundle.js"
# }

# #custom sound injection
# sounds = [
#     {"name":"explosion","src":"/assets/libros/sounds/explosion.mp3","volume":"1"}
# ]


#email hook to override deafult enail sender:
# override_email_send = "libros.custom_email.send"
# get_sender_details = "libros.custom_email.get_sender_details"

#boot info:used to add information in boot while user logged in:
# extend_bootinfo = "libros.boot.boot_session"

#website_context created in webpage doctype -> used to add context information to websites that appears globally.
website_context = {
    "favicon":"/assets/libros/image/favicon.svg",
    "company_name":"Libros",
    "time":""
}

#used to update website context for one particular page
# extend_website_page_controller_context = {
#     "frappe.www.404":"libros.www.404"
# }


#update website context created inside www/ ->for dynamic global values
# update_website_context = "libros.overrides.overrides.website_context"



#used for dynamic routes paths:
# get_web_pages_with_dynamic_routes = (
#     "libros.public.scripts.dynamic_profile.dynamic_profile" 
# )

#used to perform opertaion when website clear cache happens:
website_clear_cache = (
    "libros.overrides.overrides.clear_website_cache"
)

#used to redirect website from source to destination:
# website_redirects = [
#     {"source":"/404","target":"/test"}
# ]


# #used to handle dunamic route for websites
# website_route_rules = [
#     {
#         "from_route":"/test",
#         "to_route":"/404"
# 	}
# ]

#used to route the site to another site without changing the url path
# website_path_resolver = "libros.task.resolver"

#used to redirect to particular page when page is not found
# website_catch_all = "nothing"

#used  to oveeride default index home page
# home_page = "homepage"

#used to redirect homepage by roles:
# role_home_page = {
# 	"Library Member": "desk/libros",
# 	"Library Admin": "desk/libros"
# }

#used to set homepage via py script conditions
# get_website_user_home_page = "libros.website.get_home"

# standard_portal_menu_items = [
#     {"title": "Dashboard", "route": "/sales-order", "role": "Website User","reference_doctype":"Sales Order"},
# ]


#used to chnage brand logo in nav
# brand_html = '<div><img src="/assets/libros/image/jackie.jpeg">Come on</div>'

#used to override default template html's
# base_template = "libros/templates/my_custom_base.html"

#used to override specific template:
# base_template_map = {
#     r"sales-order/SALES-0001": "libros/templates/doc_template.html"
# }

#used to set default mail footer
# default_mail_footer = """
#  <div>
#  Sent via <a href="https://kopykat.in" target="_blank">Kopykat</a>
# </div>
# """

#used to schedule tasks also look at scheduler_tick_interval on common_site_config:
# scheduler_events = {
#     "cron":{
#         "* * * * *":["libros.task.daily_maintenance"]
#     } 
# }


#used to add extra field to timline of form view:
# additional_timeline_content = {
#     "ToDo": ["libros.timeline.todo_timeline"]
# }

#ignore the link  on doctype documnent when deleting the linked document
# ignore_links_on_delete =  ["Test"]

#used to override whitlisted method
# override_whitelisted_methods = {
#     "frappe.client.get_count":"libros.api.custom_get_count"
# }


#used to override controller methods
# doc_events = {
#     "Test":{
#         "after_insert":"libros.crud.custom_after_insert"
#     }
# }

#used to override/extend js script in doctype
doctype_js = {
    "Test":"public/js/test.js"
}


#WORKS ON timeo of login
# on_login = "libros.overrides.overrides.successful_login"
# works after login
# on_session_creation = "libros.overrides.overrides.allocate_free_credits"
# works when
# on_logout = "libros.overrides.overrides.on_logout"


#used to export meta data of doctype is separate folder fixtures/<doctype_name>.json:
# fixtures = [
#     "ToDo"
# ]

#used to set doc visibilty permission based on user.
# permission_query_condition = {
#     "ToDo":"libros.permissions.todo_query"
# }

#
# auto_cancel_exempted_doctypes = ["Hero"]


#used to add custom methods and filter to jinja
# jinja = {
#     "methods":[
#         "libros.jinja.methods",
#          "libros.utils.get_fullname"
#     ]
# }

#
# notification_config = "libros.notification.get_config"


#used to hide the user data fields 
# user_data_fields  =[
#     {
#         "doctype": "Student Profile",
#         "filter_by": "email",
#         "redact_fields":["email","phone"]
#     }
# ]


#used to create frappe's signup form 
# signup_form_template = "libros/templates/signup-form.html"


#used to mainpulate list view(for specific doctype) :
# doctype_list_js = {"List View":"public/js/doctype_list.bundle.js"}


# used to customize tree doctype view:
# doctype_tree_js 

#used to customize calendar view
# doctype_calendar_js = {"Calendar View":"public/js/"}


#used to add our own icons
# app_include_icons = "libros/public/image/svg-pack.svg"

#used to create website for doctype records insode doctype/template/.html
# website_generators = ["Book"]

# sqlite_search = ['libros.search.LibrosSearch']




































# Apps
# ------------------

# required_apps = []

# Each item in the list will be shown as an app in the apps page
# add_to_apps_screen = [
# 	{
# 		"name": "libros",
# 		"logo": "/assets/libros/logo.png",
# 		"title": "Libros",
# 		"route": "/libros",
# 		"has_permission": "libros.api.permission.has_app_permission"
# 	}
# ]

# Includes in <head>
# ------------------

# include js, css files in header of desk.html
# app_include_css = "/assets/libros/css/libros.css"
# app_include_js = "/assets/libros/js/libros.js"
# app_include_js = "custom_desk.bundle.js"

# include js, css files in header of web template
# web_include_css = "/assets/libros/css/libros.css"
# web_include_js = "/assets/libros/js/libros.js"

# include custom scss in every website theme (without file extension ".scss")
# website_theme_scss = "libros/public/scss/website"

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
# app_include_icons = "libros/public/icons.svg"

# Home Pages
# ----------

# application home page (will override Website Settings)
# home_page = "login"

# Desk user home page (by Role) - redirect to Libros workspace on login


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
# 	"methods": "libros.utils.jinja_methods",
# 	"filters": "libros.utils.jinja_filters"
# }

# Installation
# ------------

# before_install = "libros.install.before_install"
# after_install = "libros.install.after_install"

# Uninstallation
# ------------

# before_uninstall = "libros.uninstall.before_uninstall"
# after_uninstall = "libros.uninstall.after_uninstall"

# Integration Setup
# ------------------
# To set up dependencies/integrations with other apps
# Name of the app being installed is passed as an argument

# before_app_install = "libros.utils.before_app_install"
# after_app_install = "libros.utils.after_app_install"

# Integration Cleanup
# -------------------
# To clean up dependencies/integrations with other apps
# Name of the app being uninstalled is passed as an argument

# before_app_uninstall = "libros.utils.before_app_uninstall"
# after_app_uninstall = "libros.utils.after_app_uninstall"

# Build
# ------------------
# To hook into the build process

# after_build = "libros.build.after_build"

# Desk Notifications
# ------------------
# See frappe.core.notifications.get_notification_config

# notification_config = "libros.notifications.get_notification_config"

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


#doc events
# doc_events = {
#     "ToDo":{
#         "validate":"libros.libros.api.greet"
# 	} #doc events
    
# }
#doc actions
# doc_actions = {
#     "ToDo":{
#         "assign":"libros.libros.actions.on_assign"
# 	}
# }




# Scheduled Tasks
# ---------------

# scheduler_events = {
# 	"all": [
# 		"libros.tasks.all"
# 	],
# 	"daily": [
# 		"libros.tasks.daily"
# 	],
# 	"hourly": [
# 		"libros.tasks.hourly"
# 	],
# 	"weekly": [
# 		"libros.tasks.weekly"
# 	],
# 	"monthly": [
# 		"libros.tasks.monthly"
# 	],
# }


# Testing
# -------

# before_tests = "libros.install.before_tests"

# Extend DocType Class
# ------------------------------
#
# Specify custom mixins to extend the standard doctype controller.
# extend_doctype_class = {
# 	"Task": "libros.custom.task.CustomTaskMixin"
# }

# Overriding Methods
# ------------------------------
#
# override_whitelisted_methods = {
# 	"frappe.desk.doctype.event.event.get_events": "libros.event.get_events"
# }
#
# each overriding function accepts a `data` argument;
# generated from the base implementation of the doctype dashboard,
# along with any modifications made in other Frappe apps
# override_doctype_dashboards = {
# 	"Task": "libros.task.get_dashboard_data"
# }

# exempt linked doctypes from being automatically cancelled
#
# auto_cancel_exempted_doctypes = ["Auto Repeat"]

# Ignore links to specified DocTypes when deleting documents
# -----------------------------------------------------------

# ignore_links_on_delete = ["Communication", "ToDo"]

# Request Events
# ----------------
before_request = ["libros.utils.before_request"]
after_request = ["libros.utils.after_request"]

# Job Events
# ----------
# before_job = ["libros.utils.before_job"]
# after_job = ["libros.utils.after_job"]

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
# 	"libros.auth.validate"
# ]


# Automatically update python controller files with type annotations for this app.
# export_python_type_annotations = True

default_log_clearing_doctypes = {
	"Notification Log": 1  # days to retain logs
}

# Translation
# ------------
# List of apps whose translatable strings should be excluded from this app's translations.
# ignore_translatable_strings_from = []



