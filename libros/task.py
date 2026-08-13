import frappe

def daily_maintenance():
    frappe.log_error(
        title="Scheduler Test",
        message="Scheduler is running"
    )

# def resolver(path):
#     if path in ["","test"]:
#         return "404"
#     return path