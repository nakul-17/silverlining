frappe.listview_settings['Employee Checkin'] = {
    refresh: function(listview) {
        listview.page.add_inner_button("Create Auto Checkin", function() {
        
           frappe.call({
				method:'silverlining.custom python.checkins.create_employee_checkin',
				freeze: true,
				callback: function() {
					listview.refresh();
				}
			});
        });
    },
};