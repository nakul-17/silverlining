# import frappe

# def update_item_customer_detail(doc, method):
#     frappe.logger().error("Function update_item_customer_detail triggered", "update_item_customer_detail")

#     try:
#         sales_invoice_name = doc.name
#         customer = doc.customer

#         if not customer:
#             frappe.logger().error(f"Sales Invoice {sales_invoice_name} has no customer", "update_item_customer_detail")
#             return

#         frappe.logger().error(f"Sales Invoice: {sales_invoice_name}, Customer: {customer}", "update_item_customer_detail")

#         for item in doc.items:
#             item_code = item.item_code
#             frappe.logger().error(f"Processing item: {item_code}", "update_item_customer_detail")
#             frappe.msgprint(item_code)

#             # Fetch relevant sales invoice item data for the item
#             sales_invoice_items = frappe.db.sql("""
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

#             frappe.logger().error(f"Fetched {len(sales_invoice_items)} items for item {item_code}", "update_item_customer_detail")

#             # Fetch the Item document
#             item_doc = frappe.get_doc('Item', item_code)

#             # Ensure customer_items is initialized
#             if not hasattr(item_doc, 'customer_items'):
#                 frappe.logger().error(f"Item {item_code} has no attribute 'customer_items'", "update_item_customer_detail")
#                 continue

#             for invoice_item in sales_invoice_items:
#                 # Check if the data is available
#                 if invoice_item.get('from_date') and invoice_item.get('to_date'):
                    
#                     frappe.logger().error(f"Processing item {item_code} for invoice {invoice_item['invoice']}", "update_item_customer_detail")
#                     item_doc.parent= item_code
#                     item_doc.from_date= invoice_item.from_date
#                     item_doc.to_date= invoice_item.to_date
#                     item_doc.save()
#                     # Prepare data to update the Item Customer Detail table
#                     # data = {
#                     #     'customer_name': invoice_item['customer'],
#                     #     'from_date': invoice_item['from_date'],
#                     #     'to_date': invoice_item['to_date'],
#                     # }

#                     # Find existing entry in the Item Customer Detail child table
#                     # existing_entry = None
#                     # for detail in item_doc.customer_items:
#                     #     if detail.customer_name == invoice_item['customer']:
#                     #         existing_entry = detail
#                     #         break

#                     # if existing_entry:
#                     #     # Update existing entry
#                     #     for key, value in data.items():
#                     #         setattr(existing_entry, key, value)
#                     #     frappe.logger().error(f"Updated entry for item {item_code} and customer {invoice_item['customer']}", "update_item_customer_detail")
#                     # else:
#                     #     # Create new entry
#                     #     item_doc.append('customer_items', data)
#                     #     frappe.logger().error(f"Inserted new entry for item {item_code} and customer {invoice_item['customer']}", "update_item_customer_detail")

#                     # # Save the item document
#                     # item_doc.save()

#         frappe.db.commit()
#         frappe.logger().error("Item Customer Detail update committed", "update_item_customer_detail")

#     except Exception as e:
#         frappe.logger().error(f"Error in update_item_customer_detail: {str(e)[:140]}", "update_item_customer_detail")
                
# import frappe

# @frappe.whitelist()
# def update_item_child_table(sales_invoice_name):
#     sales_invoice = frappe.get_doc("Sales Invoice", sales_invoice_name)
    
#     for item in sales_invoice.items:
#         if item.item_code:
#             item_details = frappe.db.sql("""
#                 SELECT 
#                     sii.parent AS invoice, 
#                     sii.from_date, 
#                     sii.to_date,
#                     sii.reference_code,
#                     si.customer
#                 FROM `tabSales Invoice Item` AS sii
#                 JOIN `tabSales Invoice` AS si
#                     ON sii.parent = si.name
#                 WHERE sii.item_code = %s 
#                   AND si.customer = %s 
                 
#             """, (item.item_code, sales_invoice.customer), as_dict=True)
            
#             for detail in item_details:
#                 # Check if the child table entry already exists
#                 exists = frappe.db.exists("Item Customer Detail", {
#                     "parent": item.item_code,
#                     "parenttype": "Item",
#                     "parentfield": "customer_items",
#                     "customer_name": detail.customer,
#                     "from_date": detail.from_date,
#                     "to_date": detail.to_date,
#                     "ref_code": detail.reference_code
#                 })
                
#                 if not exists:
#                     child = frappe.get_doc({
#                         "doctype": "Item Customer Detail",
#                         "parent": item.item_code,
#                         "parenttype": "Item",
#                         "parentfield": "customer_items",
#                         "customer_name": detail.customer,
#                         "from_date": detail.from_date,
#                         "to_date": detail.to_date,
#                         "ref_code": detail.reference_code
#                     })
#                     child.insert(ignore_permissions=True)
    
#     return "success"



# @frappe.whitelist()
# def delete_item_child_table_on_cancel(sales_invoice_name):
#     sales_invoice = frappe.get_doc("Sales Invoice", sales_invoice_name)
    
#     for item in sales_invoice.items:
#         if item.item_code:
#             # Delete entries for this item and customer
#             frappe.db.delete("Item Customer Detail", {
#                 "parent": item.item_code,
#                 "parenttype": "Item",
#                 "parentfield": "customer_items",
#                 "customer_name": sales_invoice.customer
#             })

#     return "success"
import frappe

@frappe.whitelist()
def update_item_child_table(item_code, customer, from_date, to_date, reference_code, sales_invoice_name):
    try:
        # Check if the entry already exists
        exists = frappe.db.exists("Item Customer Detail", {
            "parent": item_code,
            "parenttype": "Item",
            "parentfield": "customer_items",
            "customer_name": customer,
            "from_date": from_date,
            "to_date": to_date,
            "ref_code": reference_code,
            "source_sales_invoice": sales_invoice_name
        })
        
        if not exists:
            child = frappe.get_doc({
                "doctype": "Item Customer Detail",
                "parent": item_code,
                "parenttype": "Item",
                "parentfield": "customer_items",
                "customer_name": customer,
                "from_date": from_date,
                "to_date": to_date,
                "ref_code": reference_code,
                "source_sales_invoice": sales_invoice_name
            })
            child.insert(ignore_permissions=True)
        
        return "success"
    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Update Item Child Table Error")
        return str(e)
