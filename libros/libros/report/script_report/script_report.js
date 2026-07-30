// Copyright (c) 2026, Sanjey S and contributors
// For license information, please see license.txt

frappe.query_reports["Script Report"] = {
	filters: [
		{
			fieldname: "author_country",
			label: __("Country"),
			fieldtype: "Data",
			placeholder: __("Enter Country"),
		},
	],
};
