# src/scoring.py

import re

def tokenize(text):
    """
    Tokenizes text into lowercase words (keeps only letters, numbers, and basic punctuation).
    """
    # Remove most punctuation, split by whitespace
    tokens = re.findall(r'\b[\w\-\+]+\b', text.lower())
    return set(tokens)

def extract_skills_from_text(text, skills_list):
    """
    Returns the set of required skills from skills_list found in the given text.
    """
    text_tokens = tokenize(text)
    matched_skills = {skill for skill in skills_list if skill.lower() in text_tokens}
    return matched_skills

def load_skills_list(skills_path="data/skills_list.txt"):
    """
    Loads a list of skills from a plain text file (one skill per line).
    Returns a set of skills.
    """
    try:
        with open(skills_path, "r", encoding="utf-8") as f:
            skills = {line.strip() for line in f if line.strip()}
        return skills
    except FileNotFoundError:
        # Default: hardcoded skills for demo
        return {
            "python", "django", "flask", "rest", "api", "sql", "oop", "git", "agile",
            "ci/cd", "docker", "cloud", "testing", "data", "machine", "learning",
            "nlp", "postgresql", "mysql", "javascript"
        }

def score_resume_against_job(resume_text, jd_text, skills_list=None):
    """
    Compares resume and job description by extracting skill keywords and calculating match score.
    Returns (score, matched_skills, missing_skills).
    """
    if skills_list is None:
        skills_list = load_skills_list()

    resume_skills = extract_skills_from_text(resume_text, skills_list)
    jd_skills = extract_skills_from_text(jd_text, skills_list)

    # Required skills: those mentioned in the job description
    required_skills = jd_skills
    matched_skills = resume_skills & required_skills
    missing_skills = required_skills - resume_skills

    # Calculate match score as % of required job skills found in resume
    if required_skills:
        match_score = round(100 * len(matched_skills) / len(required_skills), 2)
    else:
        match_score = 0.0

    return match_score, matched_skills, missing_skills

# For quick testing
if __name__ == "__main__":
    with open("data/sample_resume.txt", "r", encoding="utf-8") as f:
        resume = f.read()
    with open("data/job_description.txt", "r", encoding="utf-8") as f:
        jd = f.read()
    skills = load_skills_list()
    score, matched, missing = score_resume_against_job(resume, jd, skills)
    print(f"Match Score: {score}%")
    print("Matched Skills:", matched)
    print("Missing Skills:", missing)
