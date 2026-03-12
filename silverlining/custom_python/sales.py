import frappe

@frappe.whitelist()

def fetch_items(item_code, customer):
    sales_invoice_items = sales_invoice_items = frappe.db.sql("""
#                 SELECT 
#                     `tabSales Invoice Item`.parent AS invoice, 
#                     `tabSales Invoice Item`.from_date, 
#                     `tabSales Invoice Item`.to_date,
#                     `tabSales Invoice`.customer
#                 FROM `tabSales Invoice Item`
#                 JOIN `tabSales Invoice` 
#                     ON `tabSales Invoice Item`.parent = `tabSales Invoice`.name
#                 WHERE `tabSales Invoice Item`.item_code = %s 
#                   AND `tabSales Invoice`.customer = %s
#                   AND `tabSales Invoice Item`.from_date IS NOT NULL
#                   AND `tabSales Invoice Item`.to_date IS NOT NULL
#             """, (item_code, customer), as_dict=True)
    return sales_invoice_items