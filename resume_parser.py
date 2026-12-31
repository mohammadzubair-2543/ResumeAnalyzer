import re
from io import BytesIO
from pypdf import PdfReader
from docx import Document

def extract_resume_text(uploaded_file):
    """Extract text from an uploaded PDF or DOCX file without saving it."""
    if uploaded_file is None:
        raise ValueError("Please upload a PDF or DOCX resume.")
    name = uploaded_file.name.lower()
    data = uploaded_file.getvalue()
    if not data:
        raise ValueError("The uploaded document is empty.")
    try:
        if name.endswith(".pdf"):
            reader = PdfReader(BytesIO(data))
            text = "\n".join(page.extract_text() or "" for page in reader.pages)
        elif name.endswith(".docx"):
            document = Document(BytesIO(data))
            text = "\n".join(paragraph.text for paragraph in document.paragraphs)
            for table in document.tables:
                for row in table.rows:
                    text += "\n" + " ".join(cell.text for cell in row.cells)
        else:
            raise ValueError("Unsupported file type. Upload PDF or DOCX.")
    except ValueError:
        raise
    except Exception as exc:
        raise ValueError("The document could not be read. It may be corrupted or invalid.") from exc
    if not text.strip():
        raise ValueError("No readable text found. Scanned PDFs need OCR, which is not included.")
    return text.strip()

def extract_candidate_info(text):
    email = re.search(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}", text)
    phone = re.search(r"(?<!\w)(?:\+?\d[\d\s()-]{7,}\d)(?!\w)", text)
    first_line = next((line.strip() for line in text.splitlines() if line.strip()), "")
    return {"name": first_line[:80], "email": email.group(0) if email else "", "phone": phone.group(0).strip() if phone else ""}
