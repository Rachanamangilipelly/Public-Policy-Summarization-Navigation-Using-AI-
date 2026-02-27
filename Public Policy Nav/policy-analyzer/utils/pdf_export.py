from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def export_pdf(summary, path="policy_summary.pdf"):
    styles = getSampleStyleSheet()
    doc = SimpleDocTemplate(path)
    doc.build([Paragraph(summary, styles["Normal"])])
    return path
