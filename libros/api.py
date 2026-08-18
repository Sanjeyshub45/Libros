import frappe
from libros.search import LibrosSearch
# @frappe.whitelist(allow_guest=True)
# def custom_get_count(doctype, filters=None, debug=False, cache=False):
#     count = frappe.db.count(doctype)
#     return f"Count is {count}"

# @frappe.whitelist(allow_guest=True)
# def signup(username, phone, email):
#     doc = frappe.get_doc({
#         "doctype": "Signup Form",
#         "username": username,
#         "phone": phone,
#         "email": email
#     })

#     doc.insert(ignore_permissions=True)
#     frappe.db.commit()

#     return {
#         "message": "Signup Successful"
#     }
# @frappe.whitelist()
# def sumOf(a, b):
#     return int(a)+int(b)

# @frappe.whitelist(allow_guest=True)
# def login(usr,password):
#     if usr == "Administrator" and password == "rh45":
#         return "Login Success"


# @frappe.whitelist()
# def search(query, filters=None):
#     search = LibrosSearch()

#     result = search.search(query, filters=filters)

#     return result

# import frappe


# @frappe.whitelist()
# def create_todo(todo_description):
#     todo = frappe.new_doc("ToDo")
#     todo.description = todo_description
#     todo.save()

#     return todo.name

