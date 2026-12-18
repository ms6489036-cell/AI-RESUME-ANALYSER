import streamlit as st
from pypdf import PdfReader
from docx import Document


def extract_resume_text(uploaded_file):

    file_name = uploaded_file.name.lower()

    try:

        if file_name.endswith(".pdf"):

            reader = PdfReader(uploaded_file)

            text = ""

            for page in reader.pages:
                text += page.extract_text() or ""

            return text

        elif file_name.endswith(".docx"):

            document = Document(uploaded_file)

            text = ""

            for paragraph in document.paragraphs:
                text += paragraph.text + "\n"

            return text

        elif file_name.endswith(".txt"):

            return uploaded_file.getvalue().decode(
                "utf-8",
                errors="ignore"
            )

        else:
            raise ValueError("Unsupported file format")

    except Exception as error:

        raise Exception(
            f"Resume reading failed: {error}"
        )