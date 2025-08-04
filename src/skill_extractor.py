# src/skill_extractor.py

import spacy

def load_spacy_model():
    """
    Loads the spaCy English model. Downloads if not present.
    """
    try:
        nlp = spacy.load("en_core_web_sm")
    except OSError:
        import subprocess
        subprocess.run(["python", "-m", "spacy", "download", "en_core_web_sm"])
        nlp = spacy.load("en_core_web_sm")
    return nlp

def extract_skills(text, skills_list):
    """
    Extracts and returns all skills from skills_list found in text using NLP matching.
    """
    nlp = load_spacy_model()
    doc = nlp(text.lower())

    # Build a spaCy PhraseMatcher for the skills
    from spacy.matcher import PhraseMatcher
    matcher = PhraseMatcher(nlp.vocab, attr="LOWER")
    patterns = [nlp.make_doc(skill) for skill in skills_list]
    matcher.add("SKILLS", patterns)

    matched_skills = set()
    matches = matcher(doc)
    for match_id, start, end in matches:
        span = doc[start:end]
        matched_skills.add(span.text.strip().lower())

    return matched_skills

def extract_nouns_and_phrases(text, top_n=20):
    """
    Extracts most frequent nouns and noun phrases from the text for exploratory skill extraction.
    """
    nlp = load_spacy_model()
    doc = nlp(text.lower())
    noun_phrases = [chunk.text for chunk in doc.noun_chunks]
    nouns = [token.text for token in doc if token.pos_ == "NOUN"]

    from collections import Counter
    phrase_counts = Counter(noun_phrases).most_common(top_n)
    noun_counts = Counter(nouns).most_common(top_n)

    return phrase_counts, noun_counts

# For standalone testing
if __name__ == "__main__":
    skills_list = [
        "python", "django", "flask", "rest", "api", "sql", "oop", "git", "agile",
        "ci/cd", "docker", "cloud", "testing", "data", "machine learning",
        "nlp", "postgresql", "mysql", "javascript"
    ]
    # Example usage
    with open("data/sample_resume.txt", "r", encoding="utf-8") as f:
        resume_text = f.read()
    matched_skills = extract_skills(resume_text, skills_list)
    print("Matched Skills:", matched_skills)
    phrases, nouns = extract_nouns_and_phrases(resume_text)
    print("Top Noun Phrases:", phrases)
    print("Top Nouns:", nouns)
