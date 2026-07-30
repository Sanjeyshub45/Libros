// Copyright (c) 2026, Sanjey S and contributors
// For license information, please see license.txt

frappe.ui.form.on("Demo", {
	validate: function (frm) {
		if (frm.doc.gst && frm.doc.gst.length != 8) {
			frappe.msgprint("Please enter a valid 8 digit");
			frappe.validated = false;
		}
	},
});
