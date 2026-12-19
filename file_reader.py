from pypdf import PdfReader
from docx import Document


def extract_text(file):
    file.seek(0)
    filename = file.name.lower()

    if filename.endswith(".pdf"):
        reader = PdfReader(file)
        text = ""

        for page in reader.pages:
            text += (page.extract_text() or "") + "\n"

        return text.strip()

    elif filename.endswith(".docx"):
        document = Document(file)

        return "\n".join(
            p.text for p in document.paragraphs
        ).strip()

    elif filename.endswith(".txt"):
        return file.read().decode("utf-8-sig").strip()

    else:
        raise ValueError("Unsupported file format")