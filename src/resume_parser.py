# src/resume_parser.py

import pdfplumber
import re

def extract_text_from_pdf(pdf_path):
    """
    Extracts text from a PDF file using pdfplumber.
    Returns the full extracted text as a string.
    """
    all_text = []
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                all_text.append(text)
    return "\n".join(all_text)

def clean_text(text):
    """
    Basic cleaning: remove excess whitespace and normalize newlines.
    """
    # Remove consecutive spaces, keep newlines as section delimiters
    text = re.sub(r'[ \t]+', ' ', text)
    text = re.sub(r'\n{2,}', '\n\n', text)
    return text.strip()

def extract_sections(text):
    """
    (Optional) Attempts to split the resume text into named sections using headers.
    Returns a dict: {section_name: section_text}
    """
    # This can be customized for your resume styles!
    # Try to find common resume section headers
    section_headers = [
        "PROFILE", "PROFESSIONAL EXPERIENCE", "STRENGTHS AND EXPERTISE",
        "PROJECTS", "EDUCATION", "REFERENCES", "RESEARCH", "PUBLICATIONS"
    ]
    pattern = '|'.join([fr"({header})" for header in section_headers])
    split = re.split(pattern, text, flags=re.IGNORECASE)
    sections = {}
    curr_section = "START"
    sections[curr_section] = ""
    for part in split:
        if part is None:
            continue
        upper = part.strip().upper()
        if upper in section_headers:
            curr_section = upper
            sections[curr_section] = ""
        else:
            sections[curr_section] += part.strip() + "\n"
    return sections

def parse_resume(pdf_path, return_sections=False):
    """
    Main function: extracts and cleans text, optionally splits into sections.
    """
    raw_text = extract_text_from_pdf(pdf_path)
    clean = clean_text(raw_text)
    if return_sections:
        return extract_sections(clean)
    return clean

# For standalone testing
if __name__ == "__main__":
    pdf_file = "../data/sample_resume.pdf"
    full_text = parse_resume(pdf_file)
    print("===== EXTRACTED TEXT PREVIEW =====")
    print(full_text[:2000])   # Show first 2000 characters

