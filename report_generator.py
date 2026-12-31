from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, ListFlowable, ListItem
from xml.sax.saxutils import escape

def create_pdf_report(result):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=42, leftMargin=42, topMargin=42, bottomMargin=42)
    styles = getSampleStyleSheet()
    story = [Paragraph("AI-Powered Resume Analyzer", styles["Title"]), Spacer(1, 12)]
    candidate = result.get("candidate", {})
    story.append(Paragraph("Candidate: " + escape(candidate.get("name") or "Not detected"), styles["Normal"]))
    story.append(Paragraph("Target job: " + escape(result["job"].get("job_title", "Not detected")), styles["Normal"]))
    match = result["match"]
    story.append(Spacer(1, 10))
    story.append(Paragraph(f'Overall compatibility: {match["overall_score"]:.1f}%', styles["Heading2"]))
    story.append(Paragraph(f'TF-IDF text similarity: {match["text_similarity"]:.1f}% | Skill match: {match["skill_score"]:.1f}%', styles["Normal"]))
    story.append(Paragraph(escape(match["scoring_note"]), styles["Italic"]))
    for title, key in [("Matching skills","matching_skills"),("Missing mandatory skills","missing_required"),("Missing preferred skills","missing_preferred"),("Additional skills","additional_skills")]:
        story.append(Paragraph(title, styles["Heading2"]))
        values = match.get(key, [])
        story.append(Paragraph(escape(", ".join(values) if values else "None identified"), styles["BodyText"]))
    story.append(Paragraph("Recommendations", styles["Heading2"]))
    for section, content in result["ai"]["sections"].items():
        story.append(Paragraph(escape(section.replace("_"," ").title()), styles["Heading3"]))
        values = content if isinstance(content, list) else [content]
        for value in values:
            story.append(Paragraph("• " + escape(str(value)), styles["BodyText"]))
    story.append(Paragraph("Interview preparation", styles["Heading2"]))
    for category, questions in result.get("interview", {}).items():
        story.append(Paragraph(escape(category), styles["Heading3"]))
        for item in questions:
            story.append(Paragraph("<b>Q: </b>" + escape(item["question"]), styles["BodyText"]))
            story.append(Paragraph("<b>Answer: </b>" + escape(item["answer"]), styles["BodyText"]))
    doc.build(story)
    return buffer.getvalue()
