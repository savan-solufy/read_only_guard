# Read Only Guard

Read Only Guard is a Frappe app that makes selected ERPNext users read-only across the whole Desk.

It is designed for cases where one user should be able to:

- open DocTypes
- view forms
- view list views
- open reports
- print or export where standard Frappe read permissions allow it

But should not be able to:

- create records
- edit records
- submit documents
- cancel documents
- amend documents
- delete records

The goal is to make the restriction work not only for standard ERPNext DocTypes, but also for future custom DocTypes, custom modules, and most new Desk screens without needing to maintain permissions one-by-one.

## How It Works

This app uses two hooks:

- A `before_request` hook sets `frappe.flags.read_only = True` for selected users.
- A wildcard `has_permission` hook allows only read-style permissions for those users.

This means the behavior is applied globally at runtime, instead of manually configuring every DocType.

## Role Used

The app automatically creates this role during install and migrate:

- `Global Read Only User`

Any user with this role will be treated as read-only.

## Installation

Install the app on the required site:

```bash
bench --site <your-site> install-app read_only_guard
bench --site <your-site> migrate
```

If the app is not yet present in your bench as a repository, you can fetch it first:

```bash
bench get-app <repo-url> --branch develop
```

## Setup

1. Open the target site.
2. Open the user you want to restrict.
3. Assign the role `Global Read Only User`.
4. Save the user.
5. Ask that user to log out and log in again.

## Behavior

For users with the `Global Read Only User` role:

- forms should open in read-only mode
- create actions should be blocked
- write, submit, cancel, amend, and delete actions should be blocked
- reports and standard read access should continue to work
- future custom DocTypes should also follow the same rule

Users not assigned this role are unaffected.

## Login Safety

The app intentionally skips forcing read-only mode during the `/api/method/login` request.

This is important because login needs normal request handling, and forcing database read-only transaction behavior during login can break authentication flow.

## Files

Main files in this app:

- `read_only_guard/hooks.py`
- `read_only_guard/access.py`
- `read_only_guard/install.py`
- `read_only_guard/constants.py`

## Notes

- `Administrator` and `Guest` are excluded from this rule by code.
- The app currently uses app metadata email `savan.p.solufy@solufy.com` because Frappe app scaffolding requires a valid email format.
- Requested branch for this app is `develop`.

## Development

This app uses `pre-commit` for formatting and linting.

Enable it with:

```bash
cd apps/read_only_guard
pre-commit install
```

Configured tools include:

- `ruff`
- `eslint`
- `prettier`
- `pyupgrade`

## License

MIT
