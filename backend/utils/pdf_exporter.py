from fpdf import FPDF
from datetime import datetime


class SmartOpsPDF(FPDF):
    def header(self):
        self.set_fill_color(15, 32, 56)
        self.rect(0, 0, 210, 20, 'F')
        self.set_font("Helvetica", "B", 14)
        self.set_text_color(255, 255, 255)
        self.cell(0, 20, "SmartOps AI Dashboard", align="C", ln=True)
        self.set_text_color(0, 0, 0)

    def footer(self):
        self.set_y(-15)
        self.set_font("Helvetica", "I", 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f"Generated on {datetime.now().strftime('%d-%b-%Y %H:%M')}  |  Page {self.page_no()}", align="C")


def generate_log_pdf(analysis: dict) -> bytes:
    pdf = SmartOpsPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Title
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(15, 32, 56)
    pdf.ln(5)
    pdf.cell(0, 10, "AI Log Analysis Report", ln=True, align="C")
    pdf.ln(3)

    # File info
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 6, f"File: {analysis.get('filename', 'N/A')}   |   Analysed: {datetime.now().strftime('%d-%b-%Y %H:%M')}", ln=True, align="C")
    pdf.ln(6)

    # Severity badge
    severity = analysis.get("severity", "LOW")
    color_map = {"LOW": (34, 197, 94), "MEDIUM": (251, 191, 36), "HIGH": (249, 115, 22), "CRITICAL": (239, 68, 68)}
    r, g, b = color_map.get(severity, (34, 197, 94))
    pdf.set_fill_color(r, g, b)
    pdf.set_text_color(255, 255, 255)
    pdf.set_font("Helvetica", "B", 12)
    pdf.cell(0, 10, f"  Severity: {severity}", ln=True, fill=True)
    pdf.ln(4)

    # KPI row
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Summary Statistics", ln=True)
    pdf.set_draw_color(200, 200, 200)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(3)

    pdf.set_font("Helvetica", "", 10)
    pdf.set_fill_color(240, 244, 255)
    pdf.cell(60, 10, f"  Errors Found: {analysis.get('error_count', 0)}", border=1, fill=True)
    pdf.cell(60, 10, f"  Warnings: {analysis.get('warning_count', 0)}", border=1, fill=True)
    pdf.cell(70, 10, f"  Severity: {severity}", border=1, fill=True, ln=True)
    pdf.ln(6)

    # Summary
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "AI Summary", ln=True)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(2)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_fill_color(248, 250, 252)
    pdf.multi_cell(0, 7, analysis.get("summary", "N/A"), border=1, fill=True)
    pdf.ln(5)

    # Root Cause
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Root Cause", ln=True)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(2)
    pdf.set_font("Helvetica", "", 10)
    pdf.multi_cell(0, 7, analysis.get("root_cause", "N/A"), border=1, fill=True)
    pdf.ln(5)

    # Suggestions
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Recommended Actions", ln=True)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(2)
    pdf.set_font("Helvetica", "", 10)
    for i, s in enumerate(analysis.get("suggestions", []), 1):
        pdf.cell(0, 7, f"  {i}. {s.strip()}", ln=True)
    pdf.ln(5)

    # Top Errors
    top_errors = analysis.get("top_errors", [])
    if top_errors and top_errors[0].lower() != "none":
        pdf.set_font("Helvetica", "B", 11)
        pdf.cell(0, 8, "Top Errors Detected", ln=True)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(2)
        pdf.set_font("Helvetica", "", 10)
        for err in top_errors:
            pdf.set_fill_color(255, 235, 235)
            pdf.cell(0, 7, f"  • {err.strip()}", ln=True, fill=True, border=1)
        pdf.ln(5)

    # Log preview
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Log Preview (first 500 chars)", ln=True)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(2)
    pdf.set_font("Courier", "", 8)
    pdf.set_fill_color(245, 245, 245)
    preview = analysis.get("raw_log_preview", "")[:500]
    pdf.multi_cell(0, 5, preview, border=1, fill=True)

    return bytes(pdf.output())


def generate_recon_pdf(result: dict) -> bytes:
    pdf = SmartOpsPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    # Title
    pdf.set_font("Helvetica", "B", 16)
    pdf.set_text_color(15, 32, 56)
    pdf.ln(5)
    pdf.cell(0, 10, "Reconciliation Report", ln=True, align="C")
    pdf.ln(3)
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 6, f"Generated: {datetime.now().strftime('%d-%b-%Y %H:%M')}", ln=True, align="C")
    pdf.ln(6)

    # KPI Cards
    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Helvetica", "B", 11)
    pdf.cell(0, 8, "Summary KPIs", ln=True)
    pdf.line(10, pdf.get_y(), 200, pdf.get_y())
    pdf.ln(3)

    pdf.set_font("Helvetica", "B", 10)
    kpis = [
        ("Total Orders",   str(result.get("total_orders", 0)),  (79, 142, 247)),
        ("Matched",        str(result.get("matched", 0)),        (34, 197, 94)),
        ("Mismatched",     str(result.get("mismatched", 0)),     (251, 191, 36)),
        ("Unmatched",      str(result.get("unmatched", 0)),      (239, 68, 68)),
    ]
    for label, val, (r, g, b) in kpis:
        pdf.set_fill_color(r, g, b)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(45, 14, f"{label}\n{val}", border=0, fill=True, align="C")
    pdf.ln(18)

    pdf.set_text_color(0, 0, 0)
    pdf.set_font("Helvetica", "", 10)
    pdf.cell(0, 8, f"Match Rate: {result.get('match_rate', 0)}%   |   Total Gap: Rs. {result.get('total_gap_inr', 0)}", ln=True)
    pdf.ln(6)

    # Mismatch Table
    mismatch_list = result.get("mismatch_list", [])
    if mismatch_list:
        pdf.set_font("Helvetica", "B", 11)
        pdf.cell(0, 8, f"Mismatch Details ({len(mismatch_list)} records)", ln=True)
        pdf.line(10, pdf.get_y(), 200, pdf.get_y())
        pdf.ln(3)

        # Table header
        pdf.set_fill_color(15, 32, 56)
        pdf.set_text_color(255, 255, 255)
        pdf.set_font("Helvetica", "B", 9)
        pdf.cell(45, 8, "Order ID", border=1, fill=True, align="C")
        pdf.cell(35, 8, "Order Amt", border=1, fill=True, align="C")
        pdf.cell(35, 8, "Paid Amt", border=1, fill=True, align="C")
        pdf.cell(35, 8, "Gap (Rs.)", border=1, fill=True, align="C")
        pdf.cell(40, 8, "Status", border=1, fill=True, align="C", ln=True)

        # Table rows
        pdf.set_font("Helvetica", "", 9)
        for i, row in enumerate(mismatch_list[:50]):
            fill = i % 2 == 0
            pdf.set_fill_color(245, 245, 245) if fill else pdf.set_fill_color(255, 255, 255)
            status = row.get("status", "")
            if status == "Mismatched":
                pdf.set_text_color(180, 100, 0)
            elif status == "Unmatched":
                pdf.set_text_color(180, 0, 0)
            else:
                pdf.set_text_color(0, 0, 0)

            pdf.cell(45, 7, str(row.get("order_id", "")), border=1, fill=fill, align="C")
            pdf.cell(35, 7, str(row.get("amount", "")), border=1, fill=fill, align="C")
            pdf.cell(35, 7, str(row.get("paid_amount", 0)), border=1, fill=fill, align="C")
            pdf.cell(35, 7, str(row.get("gap", 0)), border=1, fill=fill, align="C")
            pdf.cell(40, 7, status, border=1, fill=fill, align="C", ln=True)
    else:
        pdf.set_text_color(34, 139, 34)
        pdf.set_font("Helvetica", "B", 12)
        pdf.cell(0, 12, "All orders matched successfully!", ln=True, align="C")

    return bytes(pdf.output())
