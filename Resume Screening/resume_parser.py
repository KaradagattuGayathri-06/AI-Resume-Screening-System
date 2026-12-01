# resume_parser.py

import fitz  # PyMuPDF


def extract_text_from_pdf(pdf_file):
    """Extract text from an uploaded PDF resume."""
    try:
        text = ""

        pdf_document = fitz.open(stream=pdf_file.read(), filetype="pdf")

        for page in pdf_document:
            text += page.get_text()

        pdf_document.close()

        return text.strip()

    except Exception as e:
        return f"Error extracting text: {e}"