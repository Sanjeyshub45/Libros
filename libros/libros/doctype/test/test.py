# Copyright (c) 2026, Sanjey S and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class Test(Document):
	def after_insert(self):
		frappe.msgprint("Insert from Original")
