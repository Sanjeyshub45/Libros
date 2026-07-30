# Copyright (c) 2026, Sanjey S and contributors
# For license information, please see license.txt

import frappe
from frappe import _


def execute(filters=None):
    columns = get_columns()

    conditions = {}

    if filters and filters.get("author_country"):
        conditions["author_country"] = filters.get("author_country")

    data = frappe.get_all(
        "Author",
        filters=conditions,
        fields=[
            "author_name",
            "author_country",
        ],
        order_by="author_name asc",
    )

    return columns, data


def get_columns():
    return [
        {
            "label": _("Author Name"),
            "fieldname": "author_name",
            "fieldtype": "Data",
            "width": 250,
        },
        {
            "label": _("Country"),
            "fieldname": "author_country",
            "fieldtype": "Data",
            "width": 180,
        },
    ]