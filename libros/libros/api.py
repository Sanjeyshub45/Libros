import frappe
from frappe.query_builder import DocType

@frappe.whitelist()
def hello():
    return "Hello from libros..."

# @frappe.whitelist()
# def getmembers():
#     return frappe.get_all(
#         "Member",fields = [
#             "first_name","last_name","email"
#         ]
#     )

# @frappe.whitelist()
# def getmembers(name):
#     return frappe.get_doc("Member", name)

@frappe.whitelist(allow_guest=True)
def create_member(name,age,access):
    doc = frappe.new_doc("Test")
    doc.username = name
    doc.age = age
    doc.access = access
    doc.insert(ignore_permissions=True)
    return doc.name

@frappe.whitelist(allow_guest = True)
def delete_member(name):
    frappe.delete_doc("Test",name,ignore_permissions=True)
    return f"Deleted {name}"

@frappe.whitelist(allow_guest=True)
def test():
    return "hello"

# def greet(doc,method):
#     frappe.msgprint("Hook executed!")
@frappe.whitelist()
def update_books():
    Book = DocType("Book")
    Author = DocType("Author")
#query builder
    records = (frappe.qb.from_(Book).join(Author).on(Book.author_name == Author.author_name).select(
        Book.name,
        Book.book_title,
        Book.status,
        Author.author_name).limit(5)   ).run(as_dict = True)

    if not records:
        return []

    #document api:
    doc = frappe.get_doc("Book",records[0]["name"])
    doc.status = "Unavailable"
    doc.save()

    #database api:
    for row in records:
        frappe.db.set_value("Book",row["name"],"status","Blocked",update_modified=False)
        
    frappe.db.commit()

    return records

@frappe.whitelist()
def todo_manipulation():
    list = frappe.get_list("ToDo",["name","description","owner"],order_by ="creation desc" ,page_length = 5)
    records = {"email":[]}
    for row in list:
        email = frappe.db.get_value("User",row["owner"],"email")
        records["email"].append(email)
        time = frappe.utils.now()
        records["time"] = time       

    return records




    

