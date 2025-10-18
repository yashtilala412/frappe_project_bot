import frappe
from frappe.model.document import Document
from frappe_project_bot.api.slack import notify_member_added  # correct path

class ProjectMember(Document):
    def after_insert(self):
        if self.active:
            notify_member_added(self.member, self.parent)
