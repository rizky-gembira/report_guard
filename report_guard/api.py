import frappe
from frappe.desk.query_report import export_query as original_export_query
from frappe.desk.query_report import run as original_run

# Tambahkan nama report di sini bila perlu
BLOCKED_REPORTS = [
    "Stock Balance",
    "Stock Ledger",
    "SKU Monitoring Control",
    "Stock On-Hand Pivoted",
]


def is_opname_user():
    if not frappe.db.exists("DocType", "User Opname"):
        return False

    return frappe.db.exists("User Opname", {
        "parenttype": "Warehouse",
        "parentfield": "custom_user_opname",
        "user": frappe.session.user,
    })


def check_access(report_name):
    if not report_name:
        return

    # Custom Report turunan ikut diblokir
    reference = frappe.db.get_value("Report", report_name, "reference_report")

    if (report_name in BLOCKED_REPORTS or reference in BLOCKED_REPORTS) and is_opname_user():
        frappe.throw(
            "Anda terdaftar sebagai user opname, tidak diizinkan membuka report ini.",
            frappe.PermissionError,
        )


@frappe.whitelist()
def run(report_name, filters=None, user=None, ignore_prepared_report=False,
        custom_columns=None, is_tree=False, parent_field=None, are_default_filters=True):
    check_access(report_name)
    return original_run(report_name, filters, user, ignore_prepared_report,
                        custom_columns, is_tree, parent_field, are_default_filters)


@frappe.whitelist()
def export_query():
    check_access(frappe.form_dict.get("report_name"))
    return original_export_query()
