import frappe

from read_only_guard.constants import READ_ONLY_ROLE


def after_install():
	ensure_role()


def after_migrate():
	ensure_role()


def ensure_role():
	if frappe.db.exists("Role", READ_ONLY_ROLE):
		return

	frappe.get_doc(
		{
			"doctype": "Role",
			"role_name": READ_ONLY_ROLE,
			"desk_access": 1,
			"is_custom": 1,
		}
	).insert(ignore_permissions=True)
