# services/resume_ranker.py
from typing import List, Tuple
from modules.file_loader import process_uploaded_resumes
from modules.embedding import get_embeddings_bulk, save_embeddings, load_embeddings
from modules.ranking import rank_resumes
from services.jd_parser import parse_job_description
from modules.utils import logger

class ResumeRanker:
    """
    End-to-end resume ranking service:
    - Upload resumes
    - Generate embeddings
    - Rank resumes for a given job description
    """
    def __init__(self):
        # Load embeddings if already saved
        self.resume_embeddings = load_embeddings()
        self.resume_texts = {}  # filename -> text

    def upload_and_process_resumes(self, uploaded_files: List):
        """
        Save uploaded resumes, extract text, and generate embeddings.
        """
        # 1. Extract text from resumes
        self.resume_texts = process_uploaded_resumes(uploaded_files)
        logger.info(f"Processed {len(self.resume_texts)} resumes.")

        # 2. Generate embeddings
        texts = list(self.resume_texts.values())
        self.resume_embeddings = get_embeddings_bulk(texts)

        # 3. Save embeddings
        save_embeddings(self.resume_embeddings)
        logger.info("Embeddings generated and saved.")

    def rank_for_job_description(self, jd_file_path: str, top_k: int = 5) -> List[Tuple[str, float]]:
        """
        Rank uploaded resumes based on a job description file.
        Returns top_k resumes as list of (filename, similarity_score)
        """
        # 1. Parse JD text
        jd_text = parse_job_description(jd_file_path)
        if not jd_text:
            logger.error("Failed to parse job description.")
            return []

        # 2. Rank resumes
        top_indices = rank_resumes(jd_text, self.resume_embeddings, top_k=top_k)

        # 3. Map indices back to filenames
        filenames = list(self.resume_texts.keys())
        top_resumes = [(filenames[idx], score) for idx, score in top_indices]

        return top_resumes

# -----------------------------
# Quick test 
# -----------------------------
if __name__ == "__main__":
    from pathlib import Path
    # Example usage
    rr = ResumeRanker()

    # Suppose you have a list of file-like objects (Streamlit/File Upload)
    uploaded_files = []  # Fill with uploaded file objects
    if uploaded_files:
        rr.upload_and_process_resumes(uploaded_files)

    # Rank for a sample JD
    jd_file = "data/job_description.pdf"
    top_resumes = rr.rank_for_job_description(jd_file, top_k=1)
    print("Top ranked resumes:", top_resumes)
