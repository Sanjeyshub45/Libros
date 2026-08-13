# Copyright (c) 2026, Sanjey S and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator


class SalesOrder(WebsiteGenerator):
	def before_save(self):
		frappe.msgprint("Hello")
		if self.select == "one":
			self.select  = "two"
		frappe.msgprint("Chnged")

		