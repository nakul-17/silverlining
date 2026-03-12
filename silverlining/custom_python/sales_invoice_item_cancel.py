import frappe

@frappe.whitelist()
def delete_item_child_table_on_cancel(sales_invoice_name):
    try:
        sales_invoice = frappe.get_doc("Sales Invoice", sales_invoice_name)
        
        for item in sales_invoice.items:
            if item.item_code:
                frappe.db.sql("""
                    DELETE FROM `tabItem Customer Detail`
                    WHERE parent = %s
                      AND parenttype = 'Item'
                      AND parentfield = 'customer_items'
                      AND source_sales_invoice = %s
                """, (item.item_code, sales_invoice_name))

        return "success"
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Delete Item Child Table Error")
        return str(e)
