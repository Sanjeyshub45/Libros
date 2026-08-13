# Copyright (c) 2026, Sanjey S and contributors
# For license information, please see license.txt

import frappe
from frappe.website.website_generator import WebsiteGenerator
import re


class Book(WebsiteGenerator):
        def before_insert(self):
                slug = self.book_title.lower()
                slug = re.sub(r"[^a-z0-9]+", "-", slug)
                slug = slug.strip("-")
                self.route = f"book/{slug}"
