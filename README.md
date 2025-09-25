Resrank- The quick resume ranker!!

DESCRIPTION:
*******
Resrank is an AI-powered agent that helps recruiters and hiring managers quickly identify the most relevant resumes for a given job description. It extracts text from resumes, generates embeddings, and ranks candidates by similarity to the JD.
*******

DESCRIPTION:
*******
Resrank is an AI-powered agent that helps recruiters and hiring managers quickly identify the most relevant resumes for a given job description. It extracts text from resumes, generates embeddings, and ranks candidates by similarity to the JD.
*******

KEY-FEATURES:
*******
-Supports resumes and JDs in PDF, DOCX, and TXT formats
-Automatic text extraction & cleaning
-Embedding generation with Transformers + PyTorch
-ranks resumes by similarity score to the JD
-Easy-to-use Streamlit UI
********

LIMITATIONS:
*******
-Works only with English text
-Requires pre-computed embeddings 
-Limited to local execution (no cloud API integration yet)
*******

TOOLS AND API'S USED:
*******
-Streamlit → User interface
-Transformers (HuggingFace) → Embedding generation
-PyTorch → Model backend
-pdfplumber, docx2txt → Resume/JD parsing
-scikit-learn, numpy, pandas → Processing & similarity scoring
-python-dotenv → Environment management
********



FUTURE IMPROVEMENTS:
**********
Support for more file formats
Add parsing for .txt, .odt, and scanned resumes using OCR (e.g., Tesseract).

Better Embedding Models
Replace the current embeddings with domain-specific or larger transformer-based models ) for improved semantic understanding.

Interactive Feedback Loop
Allow recruiters to give feedback on ranked resumes and retrain/update embeddings dynamically.

Scalability Enhancements
Store and query embeddings in a vector database (like PinecoNE) instead of local pickle files for faster similarity search.

Description:
Describe the top ranked resumes rather than just numbering them by having a llm analyse the 
extracted text the top ranked resumes.
********