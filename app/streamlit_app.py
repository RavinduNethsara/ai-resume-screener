# app/streamlit_app.py

import streamlit as st
import os

from src.resume_parser import parse_resume
from src.skill_extractor import extract_skills
from src.scoring import score_resume_against_job
from src.utils import load_text_file, load_skills_list, allowed_file, format_match_score

# --- CONFIG ---
st.set_page_config(page_title="AI Resume Screener", page_icon="📝")
st.title("📝 AI Resume Screener")

st.write(
    """
    **Upload your resume and a job description.**  
    The app will analyze your resume, extract technical and soft skills, and match them to the job requirements.
    Get instant feedback on your fit and tips to improve your match score!
    """
)

# --- SIDEBAR: Settings ---
with st.sidebar:
    st.header("Settings")
    use_spacy = st.checkbox("Use spaCy skill extraction (NLP-powered)?", value=True)
    st.markdown(
        """
        _Tip: For best results, upload PDF resumes and plain text job descriptions._  
        You can try with the sample files in the `data/` folder.
        """
    )

# --- MAIN INPUTS ---
st.subheader("1️⃣ Upload Your Resume (PDF or TXT)")
resume_file = st.file_uploader("Resume file", type=["pdf", "txt"])

st.subheader("2️⃣ Upload or Paste Job Description")
jd_file = st.file_uploader("Job Description file", type=["txt"])
jd_text_area = st.text_area("Or paste job description here")

# --- Load Skills List ---
skills_list = load_skills_list()

# --- Processing ---
if st.button("Analyze Resume!"):
    if not resume_file:
        st.warning("Please upload your resume.")
    elif not jd_file and not jd_text_area.strip():
        st.warning("Please upload or paste a job description.")
    else:
        # --- Resume: Extract text ---
        if resume_file.name.lower().endswith('.pdf'):
            with open("temp_resume.pdf", "wb") as f:
                f.write(resume_file.read())
            resume_text = parse_resume("temp_resume.pdf")
            os.remove("temp_resume.pdf")
        else:
            resume_text = resume_file.read().decode("utf-8")

        # --- Job Description: Extract text ---
        if jd_file:
            jd_text = jd_file.read().decode("utf-8")
        else:
            jd_text = jd_text_area.strip()

        # --- Skill Extraction (NLP or simple) ---
        if use_spacy:
            from src.skill_extractor import extract_skills
            resume_skills = extract_skills(resume_text, skills_list)
            jd_skills = extract_skills(jd_text, skills_list)
        else:
            from src.scoring import extract_skills_from_text
            resume_skills = extract_skills_from_text(resume_text, skills_list)
            jd_skills = extract_skills_from_text(jd_text, skills_list)

        # --- Scoring ---
        match_score, matched_skills, missing_skills = score_resume_against_job(
            resume_text, jd_text, skills_list
        )

        # --- Results ---
        st.subheader("📈 Match Score")
        st.success(f"Your resume matches **{format_match_score(match_score)}** of the required job skills!")

        st.markdown("**Matched Skills:**")
        if matched_skills:
            st.write(", ".join(sorted(matched_skills)))
        else:
            st.write("_No required skills found in resume._")

        st.markdown("**Missing Skills (from job description):**")
        if missing_skills:
            st.write(", ".join(sorted(missing_skills)))
        else:
            st.write("_Great! All required skills found in your resume._")

        st.markdown("---")
        with st.expander("See Extracted Resume Skills (Full):"):
            st.write(", ".join(sorted(resume_skills)))
        with st.expander("See Job Description Skills (Full):"):
            st.write(", ".join(sorted(jd_skills)))

        # Optionally, show resume/job text previews
        with st.expander("Preview: Resume Text"):
            st.write(resume_text[:2000])
        with st.expander("Preview: Job Description Text"):
            st.write(jd_text[:2000])

else:
    st.info("Upload your files above and click **Analyze Resume!**")

# --- Footer ---
st.caption("Day 2 of #100DaysOfPython | Built by Ravindu Nethsara | Open source on [GitHub](https://github.com/RavinduNethsara)")
