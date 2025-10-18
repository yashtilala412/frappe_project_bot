import frappe

def execute():
    # Always create the custom field
    frappe.reload_doc("core", "doctype", "user")  # make sure User DocType is loaded
    if not frappe.db.exists("Custom Field", {"dt": "User", "fieldname": "slack_id"}):
        cf = frappe.get_doc({
            "doctype": "Custom Field",
            "dt": "User",
            "fieldname": "slack_id",
            "label": "Slack ID",
            "fieldtype": "Data",
            "insert_after": "email"
        })
        cf.insert(ignore_permissions=True)
        frappe.db.commit()
        print("Slack ID field added to User.")
    else:
        print("Slack ID field already exists.")
