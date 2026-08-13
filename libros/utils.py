import frappe

def get_fullname(user):
    first_name, last_name = frappe.db.get_value(
        "User",
        user,
        ["first_name", "last_name"]
    )

    first_name = first_name or ""
    last_name = last_name or ""

    return first_name + " " + last_name

def before_request():
    if frappe.local.request.path == "/api/method/libros.api.sumOf":
        frappe.log_error(
            title="Before Request",
            message="Before activated while requesting..."
        )


def after_request():
    if frappe.local.request.path == "/api/method/libros.api.sumOf":
        frappe.log_error(
            title="After Request",
            message="After activated while requesting..."
        )



