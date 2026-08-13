import frappe 

def todo_query(user):
    if user == "Administrator":
        return frappe.get_all("ToDo")
    else:
        return frappe.get_all("ToDo",filters = {"owner":user})


