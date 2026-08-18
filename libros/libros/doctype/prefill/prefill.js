// Copyright (c) 2026, Sanjey S and contributors
// For license information, please see license.txt

frappe.ui.form.on("Prefill", {
	setup(frm) {
		let d = new frappe.ui.Dialog({
			title: "Prefill Details",
			fields: [
				{
					label: "First Name",
					fieldname: "name",
					fieldtype: "Data",
				},
			],
			primary_action_label: "Prefill",
			primary_action(values) {
				frappe.new_doc("Prefill", { first_name: values.name });
				d.hide();
			},
		});
		d.show();
	},
});
