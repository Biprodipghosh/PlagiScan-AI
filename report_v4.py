from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape, quoteattr

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


def generate_pdf_v4(scan):

    buffer = BytesIO()

    pdf = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        title="PlagiScan AI 4.0 Report",
        leftMargin=50,
        rightMargin=50
    )

    styles = getSampleStyleSheet()
    elements = []

    ai = scan.get("ai")
    web = scan.get("web")
    text = scan.get("text", "")

    elements.append(
        Paragraph(
            "PlagiScan AI 4.0",
            styles["Title"]
        )
    )

    elements.append(
        Paragraph(
            "Advanced Content Analysis Report",
            styles["Heading2"]
        )
    )

    date = datetime.now().strftime(
        "%d %B %Y, %I:%M %p"
    )

    elements.append(
        Paragraph(
            f"Generated on: {date}",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 25))

    data = [
        ["Analysis Parameter", "Result"],
        ["Total Words", str(len(text.split()))],
        ["Total Characters", str(len(text))]
    ]

    if ai is not None:

        margin = ai.get("margin")

        data.extend([
            ["Detection Model", "TextSight V23"],
            ["AI Prediction", ai["prediction"]],
            ["Detection Margin",
             str(margin) if margin is not None else "N/A"],
            ["Sections Analyzed", str(ai["chunks"])]
        ])

    else:
        data.append(["AI Detection", "Unavailable or disabled"])

    if web is not None:

        checked = web["queries_checked"]
        matched = web["matched_queries"]

        percentage = (
            f"{matched / checked * 100:.2f}%"
            if checked else "N/A"
        )

        data.extend([
            ["Phrases Checked", str(checked)],
            ["Matching Phrases", str(matched)],
            ["Checked Phrase Match Rate", percentage],
            ["Failed Searches", str(web["failed_queries"])]
        ])

    else:
        data.append(["Web Analysis", "Unavailable or disabled"])

    table = Table(
        data,
        colWidths=[245, 215],
        repeatRows=1
    )

    table.setStyle(TableStyle([

        ("BACKGROUND", (0, 0), (-1, 0),
         colors.HexColor("#172554")),

        ("TEXTCOLOR", (0, 0), (-1, 0),
         colors.white),

        ("FONTNAME", (0, 0), (-1, 0),
         "Helvetica-Bold"),

        ("ALIGN", (0, 0), (-1, -1),
         "CENTER"),

        ("ROWBACKGROUNDS", (0, 1), (-1, -1),
         [colors.white, colors.HexColor("#EFF6FF")]),

        ("GRID", (0, 0), (-1, -1),
         0.5, colors.lightgrey),

        ("TOPPADDING", (0, 0), (-1, -1), 10),

        ("BOTTOMPADDING", (0, 0), (-1, -1), 10)

    ]))

    elements.append(table)
    elements.append(Spacer(1, 20))

    # Section-wise analysis
    if ai and ai.get("details"):

        elements.append(
            Paragraph(
                "Section Analysis",
                styles["Heading2"]
            )
        )

        for section in ai["details"]:

            elements.append(
                Paragraph(
                    f"Section {section['section']} - "
                    f"{section['category']} "
                    f"(Margin: {section['margin']})",
                    styles["Normal"]
                )
            )

            elements.append(Spacer(1, 6))

    # Internet sources
    if web:

        elements.append(Spacer(1, 15))

        elements.append(
            Paragraph(
                "Matching Internet Sources",
                styles["Heading2"]
            )
        )

        seen = set()

        for item in web["sources"]:

            url = item["source"]

            if url in seen:
                continue

            if not url.startswith(("https://", "http://")):
                continue

            seen.add(url)

            elements.append(
                Paragraph(
                    f'<link href={quoteattr(url)} '
                    f'color="blue">{escape(url)}</link>',
                    styles["Normal"]
                )
            )

            elements.append(Spacer(1, 10))

        if not seen:

            elements.append(
                Paragraph(
                    "No matching sources returned.",
                    styles["Normal"]
                )
            )

        if web["failed_queries"] > 0:

            elements.append(
                Paragraph(
                    "Some searches failed. Results are incomplete.",
                    styles["Normal"]
                )
            )

    elements.append(Spacer(1, 25))

    elements.append(
        Paragraph(
            "Important Information",
            styles["Heading2"]
        )
    )

    elements.append(
        Paragraph(
            "AI detection is experimental. Detection margins "
            "are model signals, not probabilities. "
            "Web matching covers selected search snippets. "
            "These results cannot establish authorship or "
            "prove plagiarism. Manual review is recommended.",
            styles["Normal"]
        )
    )

    elements.append(Spacer(1, 30))

    elements.append(
        Paragraph(
            "Generated by PlagiScan AI 4.0",
            styles["Normal"]
        )
    )

    pdf.build(elements)

    return buffer.getvalue()