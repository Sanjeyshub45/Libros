import frappe
from frappe.utils import now

def website_context(context):
    context.favicon1 = "/assets/libros/image/favicon.svg"
    context.time = now()

def clear_website_cache(path=None):
    print("Website cache cleared...")

def successful_login():
    current_user = frappe.get_doc("User",frappe.session.user)
    print("Current User:",current_user)

def allocate_free_credits():
    if frappe.session.user == "Administrator":
        credits = 100
    else:
        credits = 50
    print(f"Session User {frappe.session.user},Credit:{credits}")

def on_logout():
    current_user = frappe.get_doc("User",frappe.session.user)
    print("Logged out User:",current_user)




    


