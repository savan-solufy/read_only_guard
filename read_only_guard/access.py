import frappe

from read_only_guard.constants import ALLOWED_PERMISSION_TYPES, READ_ONLY_ROLE, SKIPPED_USERS


def apply_user_read_only_mode():
	if is_login_request():
		return

	if not is_read_only_user():
		return

	frappe.flags.read_only = True


def has_permission(doc, ptype, user=None, debug=False):
	del debug

	if not is_read_only_user(user):
		return True

	return (ptype or "read").lower() in ALLOWED_PERMISSION_TYPES


def is_read_only_user(user=None):
	user = user or frappe.session.user

	if not user or user in SKIPPED_USERS:
		return False

	return READ_ONLY_ROLE in frappe.get_roles(user)


def is_login_request():
	request = getattr(frappe.local, "request", None)
	if not request:
		return False

	return request.path == "/api/method/login"
