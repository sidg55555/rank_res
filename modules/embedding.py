# modules/embedding.py
import os
from typing import List, Dict
from pathlib import Path
import sys
import pickle
from dotenv import load_dotenv
from transformers import AutoTokenizer, AutoModel
import torch



sys.path.append(str(Path(__file__).resolve().parent.parent))


from modules.utils import logger

# Load pre-trained model and tokenizer
model_name = "sentence-transformers/all-MiniLM-L6-v2"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModel.from_pretrained(model_name)

load_dotenv()  # By default, it looks for .env in the current directory



EMBEDDINGS_FILE = os.path.join(Path(__file__).resolve().parent.parent, "data", "embeddings.pkl")

# -----------------------------
# Functions
# -----------------------------
def get_embedding(text: str):
    inputs = tokenizer(text, return_tensors="pt", truncation=True, padding=True)
    with torch.no_grad():
        outputs = model(**inputs)
    embeddings = outputs.last_hidden_state.mean(dim=1).squeeze().numpy()
    return embeddings

def get_embeddings_bulk(texts: List[str]) -> Dict[int, List[float]]:
    """
    Generate embeddings for a list of texts.
    Returns a dictionary mapping index -> embedding vector.
    """
    embeddings_dict = {}
    for idx, text in enumerate(texts):
        vec = get_embedding(text)
        embeddings_dict[idx] = vec
        logger.info(f"Generated embedding for text index {idx}")
    return embeddings_dict

def save_embeddings(embeddings: Dict[int, List[float]], file_path: str = EMBEDDINGS_FILE):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, "wb") as f:
        pickle.dump(embeddings, f)
    logger.info(f"Saved {len(embeddings)} embeddings to {file_path}")

def load_embeddings(file_path: str = EMBEDDINGS_FILE) -> Dict[int, List[float]]:
    if not os.path.exists(file_path):
        logger.warning(f"No embeddings file found at {file_path}. Returning empty dict.")
        return {}
    with open(file_path, "rb") as f:
        embeddings = pickle.load(f)
    logger.info(f"Loaded {len(embeddings)} embeddings from {file_path}")
    return embeddings

# Test the function
# sample_text = "This is a test resume text."
# # embedding_vector = get_embedding(sample_text)
# # print("Embedding length:", len(embedding_vector))
# # print("First 5 values:", embedding_vector[:5])
# print("embedding path:", EMBEDDINGS_FILE)

# file_path = Path(EMBEDDINGS_FILE)
# print(file_path.exists())  # Should be True

# with open(file_path, "rb") as f:
#     embeddings = pickle.load(f)
#     print("Loaded successfully")
