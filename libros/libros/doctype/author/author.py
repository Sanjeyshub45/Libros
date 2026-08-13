# Copyright (c) 2026, Sanjey S and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Author(Document):
    def before_save(self):
        country = self.author_country
        if country:
            book_doc = frappe.get_doc("Book","War and Peace")
            book_doc.route = country
            book_doc.save()
          

