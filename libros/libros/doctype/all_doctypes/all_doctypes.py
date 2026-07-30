# Copyright (c) 2026, Sanjey S and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class AllDoctypes(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF
		from library_management.library_management_system.doctype.child_table.child_table import ChildTable

		active: DF.Check
		address: DF.SmallText | None
		age: DF.Int
		auto: DF.Autocomplete | None
		barcode: DF.Barcode | None
		birth_date: DF.Date | None
		code_space: DF.Code | None
		colors: DF.Color | None
		created_at: DF.Datetime | None
		description: DF.Text | None
		duration: DF.Duration | None
		email: DF.Data | None
		full_name: DF.Data | None
		gender: DF.Literal["Male", "Female", "Others"]
		height: DF.Float
		html_content: DF.HTMLEditor | None
		last_name: DF.Data | None
		markdown_editor: DF.MarkdownEditor | None
		meeting_time: DF.Time | None
		metadata: DF.JSON | None
		notes: DF.LongText | None
		percentage: DF.Percent
		pet_name: DF.Data | None
		phone: DF.Phone | None
		profile_photo: DF.AttachImage | None
		ratings: DF.Rating
		resume: DF.Attach | None
		salary: DF.Currency
		status: DF.ReadOnly | None
		table: DF.Table[ChildTable]
		table_multiselect: DF.TableMultiSelect[ChildTable]
		website: DF.Data | None
	# end: auto-generated types

	pass
