# import frappe

# @frappe.whitelist()
# def get_service_details(document_name):
#     # service_details = frappe.get_all("Item Customer Detail", filters={"parent": item_code}, fields=["*"])
#     service_details = frappe.db.sql(f""" SELECT customer_name, ref_code FROM `tabItem Customer Detail` where parent='{document_name}' """,as_dict=True) 
#     return service_details


import frappe

@frappe.whitelist()
def get_service_details(customer_name):
    service_details = frappe.db.sql("""
        SELECT customer_name, ref_code, parent, enabled, from_date, to_date 
        FROM `tabItem Customer Detail` 
        WHERE customer_name = %s
    """, customer_name, as_dict=True)
    return service_details  

