frappe.ui.form.on("JS API", {
	// before_load(frm) {
	// 	frappe.msgprint(`${frm.doc.name} is in before_load state`);
	// },

	// onload(frm) {
	// 	frappe.msgprint(`${frm.doc.name} is in onload state`);
	// },

	// onload_post_render(frm) {
	// 	frappe.msgprint(`${frm.doc.name} is in onload_post_render state`);
	// },

	// validate(frm) {
	// 	if (!frm.doc.mobile || frm.doc.mobile.length !== 10) {
	// 		frappe.msgprint({
	// 			message: `${frm.doc.name} contains invalid phone number`,
	// 			title: "Phone Number Invalid",
	// 			indicator: "red",
	// 		});

	// 		frappe.validated = false;
	// 	}
	// },

	// before_save(frm) {
	// 	frappe.throw("is in before_save state");
	// 	frm.doc.email = "sanjey@gmail.com";
	// },
	// after_save(frm){
	//     frappe.msgprint("After Save is executed...")
	// },
	// timeline_refresh(frm) {
	// 	frappe.msgprint("Timeline  is executed...");
	// },
	// email(frm) {
	// 	frm.set_value("username", frm.doc.email);
	// },
	// before_product_remove(frm){
	//     frappe.msgprint("Product Removed Successfully...");
	// }
	// before_save(frm) {
	// 	frm.set_value("email", "sanjudote45@gmail.com").then(() => {
	// 		if (frm.doc.docstatus == 1) {
	// 			frm.save("Cancel");
	// 		}
	// 	});
	// 	frm.set_value("gender", "Female");
	// 	frm.save("Update");
	// },
	// accepted(frm) {
	// 	if (frm.doc.accepted == "Yes") {
	// 		frm.disable_save();
	// 	} else {
	// 		frm.enable_save();
	// 	}
	// },
	// before_save(frm) {
	// 	// frm.save("Submit");
	// 	frm.email_doc(`Hello ${frm.doc.username}`);
	// },
	// onload_post_render(frm) {
	// 	if (frm.is_new()) {
	// 		frm.add_custom_button("ClickMe", () => {
	// 			frappe.msgprint("Button Clicked...");
	// 		});
	// 	}
	// },
	// onload(frm) {
	// 	if (!frm.doc.username) {
	// 		frm.set_intro("Please set the value of Name", "green");
	// 	}
	// },
	// onload_post_render(frm) {
	// 	frm.add_custom_button("Click for Name", () => {
	// 		frappe.msgprint(`${frm.doc.username} is your name`);
	// 	});
	// },

	onload_post_render(frm) {
		frm.add_custom_button(
			"Name",
			() => {
				frm.set_value("username", "Sanjey S");
			},
			"Automatic Filler",
		);

		frm.add_custom_button(
			"Mobile",
			() => {
				frm.set_value("mobile", "9790317406");
			},
			"Automatic Filler",
		);
		frm.add_custom_button(
			"Email",
			() => {
				frm.set_value("email", "sanjudote45@gmail.com");
			},
			"Automatic Filler",
		);
		frm.add_custom_button(
			"All",
			() => {
				frm.set_value("mobile", "9790317406");
				frm.set_value("email", "sanjudote45@gmail.com");
				frm.set_value("username", "Sanjey S");
			},
			"Automatic Filler",
		);
		frm.change_custom_button_type("All", "Automatic Filler", "warning");
	},

	// refresh(frm) {
	// 	frm.set_df_property("username", "fieldtype", "Phone");
	// },
	// setup(frm){
	// 	frm.set_query("book",()=>{
	// 		return {
	// 			filters: {
	// 				book_title : "It"
	// 			},
	// 		};
	// 	})
	// }
	// setup(frm) {
	// 	frm.add_child("items", {
	// 		product: "MacBook Air",
	// 		price: 80000,
	// 	});
	// 	frm.refresh_field("items");
	// },

	// msgprint(frm){
	// 	frappe.msgprint("Message Print Triggered....")
	// },

	// refresh(frm){
	// 	frm.trigger("msgprint")
	// }

	// refresh(frm) {
	// 	frm.add_custom_button("Get Selected Items", () => {
	// 		console.log(frm.get_selected());
	// 	});
	// },
	// refresh(frm) {
	// 	let d = new frappe.ui.Dialog({
	// 		title: "Form Dialog",
	// 		fields: [
	// 			{
	// 				label: "USER NAME",
	// 				fieldtype: "HTML",
	// 				fieldname: "username",
	// 			},
	// 		],
	// 	});

	// 	d.show();
	// 	let wrapper = $(d.fields_dict.username.wrapper);
	// 	wrapper.html(`<div class="my-control"></div>`);

	// 	let due_date = frappe.ui.form.make_control({
	// 		parent: wrapper.find(".my-control"),
	// 		df: {
	// 			label: "Due Date",
	// 			fieldname: "due_date",
	// 			fieldtype: "Date",
	// 			reqd: 1,
	// 		},
	// 		render_input: true,
	// 	});
	// },

	// refresh(frm) {
	// 	frappe.msgprint(JSON.stringify(frappe.get_route()));
	// 	console.log(frappe.get_route());
	// },
	// username(frm) {
	// 	frappe.set_route("List", "JS API", "List", { gender: "Female" });
	// },
	// refresh(frm){
	// 	var result = frappe.format("5500", { fieldtype: "Currency" });
	// 	frappe.msgprint(result);
	// }
	// refresh(frm) {
	// 	let d = new frappe.ui.Dialog({
	// 		fields: [
	// 			{
	// 				fieldname: "username",
	// 				fieldtype: "Data",
	// 				label: "Name",
	// 			},
	// 		],
	// 		title: "Test Dialog",
	// 		primary_action_label: "Test",
	// 		primary_action(values) {
				
	// 			frappe.msgprint({
	// 				title: "Test Message",
	// 				message: values.username,
	// 				indicator: "red",
	// 				primary_action: {
	// 					label: "Dialog",
	// 					server_action: "libros.libros.api.greet",
	// 					args:{d:"world"}
	// 				},
	// 			});
	// 			d.hide();
	// 		},
	// 	});
	// 	d.show();
	// },

	// refresh(frm){
	// 	frappe.throw({
	// 				title: "Test Message",
	// 				message: "Error",
	// 				indicator: "orange",
	// 			});
	// }
	// refresh(frm){
	// 	frappe.confirm("Yes/No",
	// 		()=>{
	// 		frappe.msgprint("Selected yES")
	// 	},
	// 	()=>{
	// 		frappe.msgprint("Selected nO");
	// 	})
	// }
	// refresh(frm){
	// 	frappe.warn(
	// 		"Are you sure you want to proceed?",
	// 		"<h1>There are unsaved changes on this page</h1>",
	// 		()=>{
	// 			frappe.msgprint("Continue Selected")
	// 		},
	// 		'Continue',
	// 		true
	// 	);
	// }
	// refresh(frm){
	// 	frappe.show_alert("Hello",10);
	// 	frappe.show_progress("Boosting",9,10,"Keep Tight")
	// }
	// onload_post_render(frm){
	// 	frappe.new_doc("JS API",{"username":"Sanjey S","accepted":"No"})
	// }

});
