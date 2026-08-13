import frappe

def validate():
    if frappe.session.user == "Administrator":
        frappe.throw("Error Ocurred by Administrator")
