# config.py
import os

# Base project directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Uploads and outputs directories
UPLOAD_DIR = os.path.join(BASE_DIR, "data", "uploads")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")

# Ensure directories exist
os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Groq API Key (replace with your key or load from env variable)
GROQ_API_KEY = os.getenv("GROQ_API_KEY", "your_groq_api_key_here")
