from io import BytesIO
from docx import Document
from reportlab.pdfgen import canvas
from resume_parser import extract_resume_text

class Upload:
    def __init__(self, name, data): self.name, self.data = name, data
    def getvalue(self): return self.data

def test_docx_extraction():
    doc = Document(); doc.add_paragraph("Python developer")
    out = BytesIO(); doc.save(out)
    assert "Python developer" in extract_resume_text(Upload("resume.docx", out.getvalue()))

def test_pdf_extraction():
    out = BytesIO(); pdf = canvas.Canvas(out); pdf.drawString(50, 750, "Resume Python"); pdf.save()
    assert "Resume Python" in extract_resume_text(Upload("resume.pdf", out.getvalue()))

def test_empty_upload():
    import pytest
    with pytest.raises(ValueError): extract_resume_text(Upload("resume.pdf", b""))
