frappe.ui.form.on("Test", {
	refresh: function (frm) {
		frappe.msgprint("Refreshed from Hook...")
	},
});
