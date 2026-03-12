import frappe

@frappe.whitelist()
def get_service_details(sales_invoice_name):
    service_details = frappe.db.sql("""
        SELECT 
            sii.item_code,
            sii.from_date,
            sii.to_date,
            sii.reference_code,
            sii.parent AS invoice,
            si.customer
        FROM `tabSales Invoice Item` AS sii
        JOIN `tabSales Invoice` AS si
            ON sii.parent = si.name
        WHERE si.name = %s
    """, sales_invoice_name, as_dict=True)
    return service_details
