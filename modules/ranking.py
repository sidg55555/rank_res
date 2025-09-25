# modules/ranking.py
import numpy as np
from typing import Dict, List, Tuple
from modules.embedding import get_embedding, load_embeddings
from modules.utils import logger


def cosine_similarity(vec1: List[float], vec2: List[float]) -> float:
    """
    Compute cosine similarity between two vectors.
    """
    v1 = np.array(vec1)
    v2 = np.array(vec2)
    if v1.size == 0 or v2.size == 0:
        return 0.0
    return float(np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2)))

# -----------------------------
# Ranking function
# -----------------------------
def rank_resumes(job_description: str, resume_embeddings: Dict[int, List[float]], top_k: int = 5) -> List[Tuple[int, float]]:
    """
    Rank resumes based on similarity to the job description.
    
    Args:
        job_description: Text of the job description.
        resume_embeddings: Dict mapping resume index -> embedding vector.
        top_k: Number of top resumes to return.
    
    Returns:
        List of tuples: [(resume_index, similarity_score), ...] sorted by score descending.
    """
    # Generate embedding for job description
    job_vec = get_embedding(job_description)
    if job_vec is None or job_vec.size == 0:
        logger.error("Failed to generate embedding for job description.")
        return []

    # Compute similarity scores
    scores = []
    for idx, resume_vec in resume_embeddings.items():
        sim = cosine_similarity(job_vec, resume_vec)
        scores.append((idx, sim))

    # Sort by similarity descending
    scores.sort(key=lambda x: x[1], reverse=True)

    # Return top K
    top_resumes = scores[:top_k]
    logger.info(f"Top {len(top_resumes)} resumes ranked based on similarity.")
    return top_resumes

# -----------------------------
# Quick test 
# -----------------------------
if __name__ == "__main__":
    # Load saved embeddings
    embeddings_dict = load_embeddings()
    job_desc = "Looking for a Python AI developer with experience in machine learning and NLP."
    
    top_ranked = rank_resumes(job_desc, embeddings_dict, top_k=3)
    print("Top ranked resumes:", top_ranked)
