# services/jd_parser.py
import os
from pathlib import Path
import pdfplumber
import docx2txt

# -----------------------------
# JD Parsing Function
# -----------------------------
def parse_job_description(file_path: str) -> str:
    """
    Extract text from a job description file (PDF, DOCX, TXT)
    given its file path.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"File not found: {file_path}")

    if file_path.endswith(".pdf"):
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() + "\n"
        return text.strip()

    elif file_path.endswith(".docx"):
        text = docx2txt.process(file_path)
        return text.strip()

    elif file_path.endswith(".txt"):
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read().strip()

    else:
        raise ValueError("Unsupported file format. Only PDF, DOCX, and TXT are allowed.")
