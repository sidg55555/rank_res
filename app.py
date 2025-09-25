# app.py
import streamlit as st
from services.resume_ranker import ResumeRanker

# -----------------------------
# App title
# -----------------------------
st.set_page_config(page_title="Resrank Resume Ranker", layout="wide")
st.title("📄 Resrank Resume Screening")

# -----------------------------
# Initialize ResumeRanker
# -----------------------------
ranker = ResumeRanker()

# -----------------------------
# Resume upload section
# -----------------------------
st.header("Step 1: Upload Resumes")
uploaded_files = st.file_uploader(
    "Upload multiple resumes (PDF or DOCX)", 
    type=["pdf", "docx"], 
    accept_multiple_files=True
)

if uploaded_files:
    with st.spinner("Processing resumes and generating embeddings..."):
        ranker.upload_and_process_resumes(uploaded_files)
    st.success(f"Processed {len(uploaded_files)} resumes successfully!")

# -----------------------------
# Job description upload section
# -----------------------------
st.header("Step 2: Upload Job Description")
jd_file = st.file_uploader(
    "Upload Job Description (PDF, DOCX, or TXT)", 
    type=["pdf", "docx", "txt"]
)

# -----------------------------
# Number of top resumes to show
# -----------------------------
top_k = st.number_input(
    "Number of top resumes to display", 
    min_value=1, max_value=10, value=3, step=1
)

# -----------------------------
# Rank resumes button
# -----------------------------
if jd_file and uploaded_files:
    with st.spinner("Ranking resumes..."):
        # Save JD temporarily to disk
        jd_path = f"data/{jd_file.name}"
        with open(jd_path, "wb") as f:
            f.write(jd_file.read())
        
        # Rank resumes
        top_resumes = ranker.rank_for_job_description(jd_path, top_k=top_k)
    
    st.success("✅ Ranking complete!")
    
    # Display top-ranked resume filenames in simplified format
    st.subheader(f"Top {len(top_resumes)} Resumes:")
    for idx, (filename, _) in enumerate(top_resumes, start=1):
        st.write(f"Rank {idx}: {filename}")
else:
    st.info("Upload both resumes and a job description to see the ranking.")
