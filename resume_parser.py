
from pypdf import PdfReader
from docx import Document


def extract_resume_text(uploaded_file):
    """
    Extract text from an uploaded PDF or DOCX resume.
    """

    file_name = uploaded_file.name.lower()

    try:
        uploaded_file.seek(0)

        # Extract text from PDF
        if file_name.endswith(".pdf"):
            pdf_reader = PdfReader(uploaded_file)

            text = ""

            for page in pdf_reader.pages:
                page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        # Extract text from DOCX
        elif file_name.endswith(".docx"):
            document = Document(uploaded_file)

            text = ""

            for paragraph in document.paragraphs:
                text += paragraph.text + "\n"

        else:
            raise ValueError("Only PDF and DOCX files are supported.")

        if not text.strip():
            raise ValueError(
                "No readable text found in the resume."
            )

        return text

    except Exception as e:
        raise ValueError(f"Resume extraction failed: {e}")
