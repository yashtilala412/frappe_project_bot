import frappe
import requests

def send_slack_message(channel, message):
    settings = frappe.get_doc("Slack Settings")
    token = settings.get_password("slack_bot_token")  # MUST use get_password()

    if not token:
        frappe.throw("Slack Bot Token not set in Slack Settings")

    response = requests.post(
        "https://slack.com/api/chat.postMessage",
        headers={"Authorization": f"Bearer {token}"},
        json={"channel": channel, "text": message}
    )

    result = response.json()
    if not result.get("ok"):
        frappe.throw(f"Slack API Error: {result}")

    return result
