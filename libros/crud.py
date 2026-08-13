import frappe
def custom_after_insert(doc, method=None):
    frappe.msgprint("INserted form overrided...")


