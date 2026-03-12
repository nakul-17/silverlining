
import frappe

# def timesheet(doc):
    
#     # if not user:
#     #     user = frappe.session.user
        
#     # roles = frappe.get_roles(user)

#     frappe.msgprint("helo")
#     conditions = ["Approved"]
#     # for role in roles:
#     #     if role in ["Approved"]:
#     conditions.append(f"workflow_state = '{conditions}'")

    
#     if conditions:
#         return "({})".format(" OR ".join(conditions))

#     return "1=2"

# def timesheet_approval_query(user=None):
#     frappe.msgprint("Working")
#     # Default to the current user if no user is passed
#     if not user:
#         user = frappe.session.user

#     # Fetch the employee ID for the logged-in user
#     logged_in_userid = frappe.get_all(
#         "Employee",
#         filters={"user_id": user},
#         fields=["name"],
#         as_list=True
#     )
    
#     # If no employee ID is found, return a condition that ensures no records are fetched
#     if not logged_in_userid:
#         return "1=2"
    
#     # Extract the employee ID
#     employee_id = logged_in_userid[0][0]

#     # Fetch all `reports_to` values from the Timesheet doctype
#     reports_to_list = frappe.get_all(
#         "Timesheet",
#         fields=["reports_to"],
#         as_list=True
#     )
    
#     # Extract the `reports_to` values
#     reports_to = [row[0] for row in reports_to_list if row[0]]

#     # Handle cases where the `reports_to` list is empty
#     if not reports_to:
#         return "1=2"

#     # Build SQL condition
#     if len(reports_to) == 1:
#         # For a single value, no need to use IN
#         condition = f"'{employee_id}' = '{reports_to[0]}'"
#     else:
#         # For multiple values, use IN
#         reports_to_tuple = tuple(reports_to)  # Convert to tuple for SQL syntax
#         condition = f"'{employee_id}' IN {reports_to_tuple}"

#     # Debugging: Print the generated condition
#     frappe.msgprint("Generated SQL Condition:", condition)

#     return f"({condition})"

# Latest Query
# def timesheet_approval_query(user=None):
#     frappe.msgprint("Working")

#     if not user:
#         user = frappe.session.user

#     # Check if the user is a System Manager or Administrator
#     user_roles = frappe.get_roles(user)
#     if "System Manager" in user_roles or user == "Administrator":
#         frappe.msgprint("User is System Manager or Administrator. Showing all timesheets.")
#         return "1=1"  # No restriction, fetch all timesheets

    # Fetch the employee ID for the logged-in user
    # logged_in_user = frappe.get_all(
    #     "Employee",
    #     filters={"user_id": user},
    #     fields=["name"],
    #     as_list=True
    # )

    # if not logged_in_user:
    #     return "1=2"  # No employee found, restrict access

    # employee_id = logged_in_user[0][0]

    # # Build the SQL condition to filter timesheets correctly
    # sql_condition = f"(reports_to = '{employee_id}')"
    
    # frappe.msgprint(f"Generated SQL Condition: {sql_condition}")

    # return sql_condition

def timesheet_approval_query(user=None):
    # frappe.msgprint("Working")

    if not user:
        user = frappe.session.user

    # Check if the user is a System Manager or Administrator
    user_roles = frappe.get_roles(user)
    if "System Manager" in user_roles or user == "Administrator":
        # frappe.msgprint("User is System Manager or Administrator. Showing all timesheets.")
        return "1=1"  # No restriction, fetch all timesheets

    # Fetch the employee ID for the logged-in user
    logged_in_user = frappe.get_all(
        "Employee",
        filters={"user_id": user},
        fields=["name"],
        as_list=True
    )

    if not logged_in_user:
        return "1=2"  # No employee found, restrict access

    employee_id = logged_in_user[0][0]

    # Include both cases: Assigned reports_to and old timesheets created by the user
    sql_condition = f"(reports_to = '{employee_id}' OR owner = '{user}')"

    # frappe.msgprint(f"Generated SQL Condition: {sql_condition}")

    return sql_condition






# import frappe

# @frappe.whitelist()
# def get_approvable_timesheets():
#     before_load:
#     user = frappe.session.user
#     print("Hello")
#     # Get the employee ID of the logged-in user
#     employee = frappe.db.get_value("Employee", {"user_id": user}, "name")
#     if not employee:
#         return []

#     # Get Timesheets where the employee is listed as "Reports To"
#     timesheets = frappe.get_all(
#         "Timesheet",
#         filters={"reports_to": employee, "status": ["not in", ["Approved", "Rejected"]]},
#         fields=["name"]
#     )

#     return [ts.name for ts in timesheets]
