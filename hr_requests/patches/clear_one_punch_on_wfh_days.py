# Copyright (c) 2026 Abdulrahman Aloqayli
# SPDX-License-Identifier: MIT

import frappe

from hr_requests import wfh


def execute():
	"""With Basma: Absent days that an approved Work From Home Request turned into Work From Home before
	wfh.mark_day cleared Basma's One Punch flag still carry it, so Basma asks to justify them. Clear it."""
	if not wfh.has_one_punch_field():
		return
	frappe.db.set_value(
		"Attendance",
		{"docstatus": 1, "status": wfh.STATUS, wfh.REQUEST_FIELD: ("is", "set"), wfh.ONE_PUNCH_FIELD: 1},
		wfh.ONE_PUNCH_FIELD,
		0,
		update_modified=False,
	)
