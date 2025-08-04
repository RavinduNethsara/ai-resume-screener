# src/utils.py

import os

def load_text_file(filepath):
    """
    Loads a text file and returns its contents as a string.
    """
    with open(filepath, "r", encoding="utf-8") as f:
        return f.read()

def save_text_file(filepath, text):
    """
    Saves text to a file.
    """
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(text)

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
        # Return a default sample skill list
        return {
            "python", "django", "flask", "rest", "api", "sql", "oop", "git", "agile",
            "ci/cd", "docker", "cloud", "testing", "data", "machine learning",
            "nlp", "postgresql", "mysql", "javascript"
        }

def allowed_file(filename, allowed_extensions={"pdf", "txt"}):
    """
    Checks if the file extension is allowed for upload.
    """
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_extensions

def format_match_score(score):
    """
    Format the match score as a percentage string.
    """
    return f"{score:.2f}%"

