app_name = "report_guard"
app_title = "Report Guard"
app_publisher = "Rizky Ismail"
app_description = "Blokir report untuk user opname"
app_email = "mr.rizky.idn@outlook.com"
app_license = "MIT"

override_whitelisted_methods = {
    "frappe.desk.query_report.run": "report_guard.api.run",
    "frappe.desk.query_report.export_query": "report_guard.api.export_query",
}
