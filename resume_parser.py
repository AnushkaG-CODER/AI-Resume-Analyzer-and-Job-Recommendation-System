
from pypdf import PdfReader
from docx import Document



def extract_resume_text(uploaded_file):
    """
    Extract text from an uploaded PDF or DOCX resume.
    Preserve PDF layout and line breaks where possible.
    """

    file_name = uploaded_file.name.lower()

    try:
        uploaded_file.seek(0)

        if file_name.endswith(".pdf"):

            pdf_reader = PdfReader(uploaded_file)
            text = ""

            for page in pdf_reader.pages:

                # Extract PDF text while preserving layout
                try:
                    page_text = page.extract_text(
                        extraction_mode="layout"
                    )
                except TypeError:
                    page_text = page.extract_text()

                if page_text:
                    text += page_text + "\n"

        elif file_name.endswith(".docx"):

            document = Document(uploaded_file)

            text = "\n".join(
                paragraph.text
                for paragraph in document.paragraphs
                if paragraph.text.strip()
            )

        else:
            raise ValueError(
                "Only PDF and DOCX files are supported."
            )

        if not text.strip():
            raise ValueError(
                "No readable text found in the resume."
            )

        return text

    except Exception as e:
        raise ValueError(
            f"Resume extraction failed: {e}"
        )
