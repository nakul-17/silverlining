import frappe

def submit_customer_feedback(feedback_doc_name):
    # Fetch the document by name dynamically
    doc = frappe.get_doc('New Customer Feedback Form', feedback_doc_name)

    # Check if the document is in draft (docstatus 0)
    if doc.docstatus == 0:
        doc.submit()  # Submit the document
        frappe.db.commit()  # Commit the transaction to make the submission permanent
        return f"Document {doc.name} has been submitted successfully."
    else:
        return f"Document {doc.name} is already submitted."

# import frappe

# @frappe.whitelist()
# def submit_document(docname):
#     # Get the document by name
#     doc = frappe.get_doc('New Customer Support Feedback', docname)

#     # Check if the document is in draft (docstatus = 0)
#     if doc.docstatus == 0:
#         # Submit the document
#         doc.submit()
#         frappe.db.commit()  # Commit the transaction to apply changes
#         return True  # Indicate success
#     else:
#         return False  # Return False if already submitted or no changes needed
