from docx import Document
from PyPDF2 import PdfReader

def extract_from_pdf(file_path: str)->str:
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def extract_from_doc(file_path: str)->str:
    doc = Document(file_path)
    text = "\n".join([para.text for para in doc.paragraphs])
    return text
