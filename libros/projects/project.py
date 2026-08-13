import frappe

def get_context(context):
    member = frappe.get_doc("Book",frappe.form_dict.name)
    context.member = member