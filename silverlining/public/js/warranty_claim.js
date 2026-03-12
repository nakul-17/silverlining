// Copyright (c) 2015, Frappe Technologies Pvt. Ltd. and Contributors
// License: GNU General Public License v3. See license.txt


frappe.ui.form.on("Warranty Claim", {
	
	refresh: function(frm) {
		frappe.call({
			method:"silverlining.custom_nepali_date.get_converted_date",
			args: {
				date: frm.doc.complaint_date
			},
			callback: function(resp){
				if(resp.message){
					cur_frm.set_value("complaint_date_nepali",resp.message)
				}
			}
		})
	},
	complaint_date: function(frm){
		frappe.call({
			method:"silverlining.custom_nepali_date.get_converted_date",
			args: {
				date: frm.doc.complaint_date
			},
			callback: function(resp){
				if(resp.message){
					cur_frm.set_value("complaint_date_nepali",resp.message)
				}
			}
		})
	},
	warranty_expiry_date: function(frm){
		frappe.call({
			method:"silverlining.custom_nepali_date.get_converted_date",
			args: {
				date: frm.doc.warranty_expiry_date
			},
			callback: function(resp){
				if(resp.message){
					cur_frm.set_value("warranty_expiry_date_nepali",resp.message)
				}
			}
		})
	},
	amc_expiry_date: function(frm){
		frappe.call({
			method:"silverlining.custom_nepali_date.get_converted_date",
			args: {
				date: frm.doc.amc_expiry_date
			},
			callback: function(resp){
				if(resp.message){
					cur_frm.set_value("amc_expiry_date_nepali",resp.message)
				}
			}
		})
	},
});

