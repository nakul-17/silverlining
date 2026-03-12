from __future__ import unicode_literals
import frappe
from frappe.model.document import Document
from datetime import datetime

@frappe.whitelist()
def create_employee_checkin():
    # Get today's date
    today_date = datetime.now().strftime('%Y-%m-%d')
    
    # Fetch data from "Automatic Checkin Employee" doctype
    automatic_checkins = frappe.get_all("Automatic Checkin employee",
                                        fields=['employee', 'checkin_time','checkout_time','employee_name'])
    
    if not automatic_checkins:
        frappe.msgprint("There are no employees set.")
        return
    
    for checkin in automatic_checkins:
        # Check if a check-in entry already exists for the employee and today's date
        existing_checkin = frappe.db.exists(
            "Employee Checkin",
            {
                "employee": checkin.employee,
                "time": ("between", [today_date + " 00:00:00", today_date + " 23:59:59"]),
            }
        )
        
        if existing_checkin:
            frappe.msgprint(f"Check-in already exists for <b>{checkin.employee_name}</b> for today.")
        else:
            # Check if checkin_time is not None before proceeding
            if checkin.checkin_time:
                # Ensure checkin_time is converted to string before concatenating
                checkin_time_str = str(checkin.checkin_time)
                # Create Employee Checkin document for check-in time
                checkin_datetime = datetime.strptime(today_date + " " + checkin_time_str, '%Y-%m-%d %H:%M:%S')
                employee_checkin_in = frappe.get_doc({
                    "doctype": "Employee Checkin",
                    "employee": checkin.employee,
                    "time": checkin_datetime,
                    "log_type": "IN"
                })
                employee_checkin_in.insert()
                
                # Create Employee Checkin document for checkout time
                checkout_datetime = datetime.strptime(today_date + " " + str(checkin.checkout_time), '%Y-%m-%d %H:%M:%S')
                employee_checkin_out = frappe.get_doc({
                    "doctype": "Employee Checkin",
                    "employee": checkin.employee,
                    "time": checkout_datetime,
                    "log_type": "OUT"
                })
                employee_checkin_out.insert()
            else:
                frappe.msgprint(f"Check-in time is missing for <b>{checkin.employee_name}</b>.")
    
            frappe.msgprint(f"Employee Checkin created successfully for employee <b>{checkin.employee_name}</b>.")
