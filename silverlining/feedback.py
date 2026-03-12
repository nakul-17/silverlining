import frappe

@frappe.whitelist()
def send_feedback_email(issue_id, customer_email):
    issue = frappe.get_doc('Issue', issue_id)
    feedback_form_url = f'/feedback-form?issue_id={issue_id}'
    feedback_email_subject = 'Feedback for Closed Issue #{0}'.format(issue_id)
    feedback_email_content = 'Dear Customer, please provide your feedback by clicking the following link: {0}'.format(feedback_form_url)

    frappe.sendmail(
        recipients=[customer_email],
        subject=feedback_email_subject,
        message=feedback_email_content
    )

    return True
