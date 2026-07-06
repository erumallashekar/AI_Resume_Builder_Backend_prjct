import pdfplumber
import docx
import spacy
import re

nlp = spacy.load("en_core_web_sm")

def extract_text_from_pdf(file_path):
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text

def extract_text_from_docx(file_path):
    doc = docx.Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs])

def parse_resume(file_path):
    # Extract text depending on file type
    if file_path.endswith(".pdf"):
        text = extract_text_from_pdf(file_path)
    elif file_path.endswith(".docx"):
        text = extract_text_from_docx(file_path)
    else:
        return {}

    doc = nlp(text)

    # Extract basic info
    name = ""
    email = ""
    phone = ""
    skills = []
    education = []
    experience = []

    # Regex for email/phone
    email_match = re.search(r"[\w\.-]+@[\w\.-]+", text)
    phone_match = re.search(r"\+?\d[\d\s-]{8,}", text)

    if email_match:
        email = email_match.group(0)
    if phone_match:
        phone = phone_match.group(0)

    # Use spaCy NER for names
    for ent in doc.ents:
        if ent.label_ == "PERSON" and not name:
            name = ent.text
        elif ent.label_ == "ORG":
            education.append(ent.text)
        elif ent.label_ == "WORK_OF_ART":
            experience.append(ent.text)

    # Simple skill extraction (keywords)
    skill_keywords = ["Python", "Django", "SQL", "Java", "C++", "Machine Learning", "AI"]
    for skill in skill_keywords:
        if skill.lower() in text.lower():
            skills.append(skill)

    return {
        "name": name,
        "email": email,
        "phone": phone,
        "skills": skills,
        "education": education,
        "experience": experience,
        "summary": text[:500]  # first 500 chars as summary
    }
