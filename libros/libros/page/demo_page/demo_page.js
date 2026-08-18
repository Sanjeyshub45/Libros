frappe.pages["demo-page"].on_page_load = function (wrapper) {
	var page = frappe.ui.make_app_page({
		parent: wrapper,
		title: "Demo Page",
		single_column: true,
	});
	//working
	// page.set_title("Title Chnaged");
	// page.set_indicator("Pending", "yellow");
	// page.clear_indicator();
	// let $btn = page.set_primary_action(
	// 	"New",
	// 	() => {
	// 		frappe.msgprint("Created...");
	// 	},
	// 	"cloud-arrow",
	// );
	// page.clear_primary_action();
	// page.add_menu_item("Send Email", () => {
	// 	frappe.msgprint("Email Sent");
	// });
	// page.clear_menu();
	// page.add_action_item("Delete", () => delete_items());
	// page.clear_actions_menu();
	// page.add_inner_button("Update Posts", () => update_posts());
	// page.add_inner_button("New Post", () => new_post(), "Make");
	// page.add_inner_button("Old Post", () => new_post(), "Make");
	//inner buttons not hiding in mobile view even after remove
	// page.change_inner_button_type("Old Post", "Make", "danger");
	// page.change_inner_button_type("Update Posts", null, "danger");
	// page.remove_inner_button("Update Posts");
	// page.remove_inner_button("Old Post", "Make");
	// page.clear_inner_toolbar();
	// let field = page.add_field({
	// 	label: "Status",
	// 	fieldtype: "Data",
	// 	fieldname: "status",
	// 	default:"Hello"
	// });
	// let values = page.get_form_values();
	// console.log(values);
	// page.clear_fields();

	//not working
	// page.set_title_sub("Subtitle");
};
