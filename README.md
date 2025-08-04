# 📝 AI Resume Screener

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue?logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-Enabled-brightgreen?logo=streamlit)](https://streamlit.io/)
[![spaCy](https://img.shields.io/badge/spaCy-NLP-lightgreen?logo=spacy)](https://spacy.io/)
[![Open Source](https://img.shields.io/badge/Open%20Source-Yes-orange)](https://github.com/RavinduNethsara/ai-resume-screener)

---

## 🚀 Overview

**AI Resume Screener** is an NLP-powered web app that analyzes your resume, extracts technical and soft skills, and matches them to any job description. Instantly see your match score and get actionable feedback to boost your job hunt!

- **Day 2 of #100DaysOfPython: 100 Project Challenge**
- **Built with:** Python, spaCy, Streamlit, pdfplumber
- **Why:** To showcase end-to-end NLP, ML, and web app skills in one project

---

## 🖥️ Demo Screenshot

![Screenshot](path/to/screenshot.png)
<sub>_Tip: Add a screenshot from your running app!_</sub>

---

## 💡 Features

- 📄 **Upload your resume (PDF or TXT)**
- 📋 **Upload or paste any job description**
- 🔍 **Extracts and highlights skills with NLP**
- 🏆 **Shows match score and gaps instantly**
- 🗒️ **Shows all extracted and missing skills**
- 🚀 **Modern Streamlit UI (easy to use, recruiter-friendly)**

---

## 🏗️ Project Structure

ai-resume-screener/
│
├── app/
│ └── streamlit_app.py
├── data/
│ ├── sample_resume.pdf
│ ├── sample_resume.txt
│ └── job_description.txt
├── src/
│ ├── resume_parser.py
│ ├── skill_extractor.py
│ ├── scoring.py
│ └── utils.py
├── requirements.txt
├── README.md
└── .gitignore


---

## ⚡ Quickstart

1. **Clone the repo:**
    ```bash
    git clone https://github.com/RavinduNethsara/ai-resume-screener.git
    cd ai-resume-screener
    ```

2. **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    python -m spacy download en_core_web_sm
    ```

3. **Add your sample data:**
    - Put your resume as `data/sample_resume.pdf` or `.txt`
    - Put job description as `data/job_description.txt`

4. **Run the app:**
    ```bash
    streamlit run app/streamlit_app.py
    ```

---

## 📚 How It Works

1. **Resume Parsing:** Extracts all text and sections from PDF or text resumes (using pdfplumber).
2. **Skill Extraction:** NLP-powered extraction using spaCy and phrase matching.
3. **Scoring:** Compares resume skills with job requirements, calculates a match %, and displays what’s missing.
4. **UI:** Interactive Streamlit app for uploading, viewing, and analysis.

---

## ✨ Technologies Used

- [Python 3.9+](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- [spaCy](https://spacy.io/)
- [pdfplumber](https://github.com/jsvine/pdfplumber)
- [scikit-learn](https://scikit-learn.org/)
- [VS Code](https://code.visualstudio.com/)

---

## 📝 About

This is **Day 2 of my #100DaysOfPython challenge**—I’m building 100 advanced Python projects to master data science, ML, automation, and web apps.  
Follow my journey for inspiration and practical AI!

---

## 🤝 Contributing

Pull requests welcome! Suggestions and stars appreciated.

---

## 📧 Contact

**Ravindu Nethsara**  
[LinkedIn](https://www.linkedin.com/in/ravindunethsara/)  
[GitHub](https://github.com/RavinduNethsara)

---

## ⭐ If you like this project, please star the repo and follow for more!

## 📚 How It Works

1. **Resume Parsing:** Extracts all text and sections from PDF or text resumes (using pdfplumber).
2. **Skill Extraction:** NLP-powered extraction using spaCy and phrase matching.
3. **Scoring:** Compares resume skills with job requirements, calculates a match %, and displays what’s missing.
4. **UI:** Interactive Streamlit app for uploading, viewing, and analysis.

---

## ✨ Technologies Used

- [Python 3.9+](https://www.python.org/)
- [Streamlit](https://streamlit.io/)
- [spaCy](https://spacy.io/)
- [pdfplumber](https://github.com/jsvine/pdfplumber)
- [scikit-learn](https://scikit-learn.org/)
- [VS Code](https://code.visualstudio.com/)

---

## 📝 About

This is **Day 2 of my #100DaysOfPython challenge**—I’m building 100 advanced Python projects to master data science, ML, automation, and web apps.  
Follow my journey for inspiration and practical AI!

---

## 🤝 Contributing

Pull requests welcome! Suggestions and stars appreciated.

---

## 📧 Contact

**Ravindu Nethsara**  
[LinkedIn](https://www.linkedin.com/in/ravindunethsara/)  
[GitHub](https://github.com/RavinduNethsara)

---

## ⭐ If you like this project, please star the repo and follow for more!


