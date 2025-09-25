import sys
from pathlib import Path
import os
import pdfplumber
import docx2txt
from typing import List, Dict
from config import UPLOAD_DIR
from modules.utils import logger

# Add project root to path
sys.path.append(str(Path(__file__).resolve().parent.parent))


def save_uploaded_file(uploaded_file, filename: str) -> str:
    """
    Save an uploaded file to the configured upload directory.

    Args:
        uploaded_file: File-like object from Streamlit uploader.
        filename (str): Name under which the file should be saved.

    Returns:
        str: Full path of the saved file on disk.
    """
    os.makedirs(UPLOAD_DIR, exist_ok=True)
    file_path = os.path.join(UPLOAD_DIR, filename)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.read())
    logger.info(f"Saved {filename} to {file_path}")
    return file_path


def extract_text_from_pdf(file_path: str) -> str:
    """
    Extract text from all pages of a PDF file.

    Args:
        file_path (str): Path to the PDF file.

    Returns:
        str: Extracted plain text content, joined across pages.
    """
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text.strip()


def extract_text_from_docx(file_path: str) -> str:
    """
    Extract text content from a DOCX file.

    Args:
        file_path (str): Path to the DOCX file.

    Returns:
        str: Extracted plain text content.
    """
    return docx2txt.process(file_path).strip()


def extract_text(file_path: str) -> str:
    """
    Extract text from a supported file type (PDF or DOCX).

    Args:
        file_path (str): Path to the file.

    Returns:
        str: Extracted plain text content.

    Raises:
        ValueError: If the file type is unsupported.
    """
    if file_path.endswith(".pdf"):
        return extract_text_from_pdf(file_path)
    elif file_path.endswith(".docx"):
        return extract_text_from_docx(file_path)
    else:
        raise ValueError("Unsupported file format. Only PDF and DOCX are allowed.")


def process_uploaded_resumes(uploaded_files: List) -> Dict[str, str]:
    """
    Process a batch of uploaded resumes:
    - Save them to disk
    - Extract text content
    - Save extracted text as .txt files

    Args:
        uploaded_files (List): List of file-like objects uploaded by user.

    Returns:
        Dict[str, str]: Mapping of {filename: extracted_text}.
    """
    results = {}
    for uploaded_file in uploaded_files:
        filename = uploaded_file.name
        file_path = save_uploaded_file(uploaded_file, filename)

        text = extract_text(file_path)
        results[filename] = text

        # Save extracted text as .txt file
        txt_path = os.path.join(UPLOAD_DIR, f"{os.path.splitext(filename)[0]}.txt")
        with open(txt_path, "w", encoding="utf-8") as f:
            f.write(text)
        logger.info(f"Saved extracted text for {filename} to {txt_path}")

    return results
