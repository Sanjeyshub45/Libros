// Copyright (c) 2026, Sanjey S and contributors
// For license information, please see license.txt

frappe.ui.form.on("Author", {
	refresh(frm) {
        if(!frm.is_new()){
            frm.add_custom_button(__("Button"), function(){
                frappe.show_alert("Learn JS Api")
            })
        }
    },
});
