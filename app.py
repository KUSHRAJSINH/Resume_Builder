import streamlit as st
from src.parser import extract_text
from src.ranker import rank_uploaded_resumes
import tempfile
import os

st.set_page_config(page_title="Resume Screener - Day 6")

st.title("📂 AI Resume Screener (Upload Mode)")

st.subheader("📄 Upload Resumes")
uploaded_resumes = st.file_uploader(
    "Upload multiple resumes (PDF/TXT)",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

st.subheader("📝 Paste Job Description")
jd_text = st.text_area(
    "Job Description",
    height=200,
    placeholder="Paste job description here..."
)

if st.button("Analyze Candidates"):
    if not uploaded_resumes or not jd_text.strip():
        st.warning("Please upload resumes and paste job description")
    else:
        resume_texts = {}

        for file in uploaded_resumes:
            suffix = os.path.splitext(file.name)[1]

            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(file.read())
                temp_path = tmp.name

            resume_texts[file.name] = extract_text(temp_path)
            os.remove(temp_path)

        ranked = rank_uploaded_resumes(resume_texts, jd_text)

        st.success("Analysis completed")

        for idx, result in enumerate(ranked, start=1):
            st.subheader(f"#{idx} — {result['resume']}")
            st.metric("Match Score", f"{result['final_score']}%")

            st.write("✔ Matched Skills:", result["matched_skills"])
            st.write("❌ Missing Skills:", result["missing_skills"])
            st.divider()
         