import os
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def export_pdf(stats):

    os.makedirs("reports", exist_ok=True)

    filename = "reports/report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "Student Performance Report",
            styles["Title"]
        )
    )

    story.append(
        Paragraph("<br/>", styles["BodyText"])
    )

    for key, value in stats.items():

        story.append(
            Paragraph(
                f"<b>{key}</b> : {value}",
                styles["BodyText"]
            )
        )

    doc.build(story)

    return filename