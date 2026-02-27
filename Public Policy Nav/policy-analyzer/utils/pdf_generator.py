from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(summary, filename="summary.pdf"):
    pdf = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()
    content = [Paragraph(summary, styles["Normal"])]
    pdf.build(content)
    return filename
