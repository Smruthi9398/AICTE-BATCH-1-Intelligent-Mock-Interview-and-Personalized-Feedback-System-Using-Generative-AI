from fpdf import FPDF

def generate_pdf(report_text):

    pdf = FPDF()

    pdf.add_page()

    pdf.set_auto_page_break(
        auto=True,
        margin=15
    )

    pdf.set_font(
        "Arial",
        size=11
    )

    report_text = str(report_text)

    report_text = report_text.replace("•", "-")
    report_text = report_text.replace("✓", "[OK]")
    report_text = report_text.replace("✗", "[X]")

    pdf.multi_cell(
        190,
        8,
        report_text
    )

    file_name = "Interview_Report.pdf"

    pdf.output(file_name)

    return file_name