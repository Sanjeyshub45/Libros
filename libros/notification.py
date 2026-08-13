import frappe

def get_available_books():
    return frappe.db.count(
        "Book",
        {"status": "Available"}
    )

def get_config():
    return {
        "for_doctype": {
            "Book": {
                "status": "Available"
            }
        },
        "for_module_doctypes": {
            "Book": "Libros",
            "Author": "Libros",
            "Member": "Libros"
        },
        "for_module": {
            "Libros": "libros.notification.get_available_books"
        }
    }