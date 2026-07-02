import re

from assistant.parser.pdf_reader import extract_text_from_pdf
from assistant.data.skills import SKILLS_DATABASE


# ---------------------------------
# Extract Email
# ---------------------------------

def extract_email(text):
    match = re.search(
        r'[\w\.-]+@[\w\.-]+\.\w+',
        text
    )

    return match.group(0) if match else ""


# ---------------------------------
# Extract Phone Number
# ---------------------------------

def extract_phone(text):

    match = re.search(
        r'(\+?\d[\d\s\-]{8,15}\d)',
        text
    )

    return match.group(0) if match else ""


# ---------------------------------
# Extract LinkedIn
# ---------------------------------

def extract_linkedin(text):

    match = re.search(
        r'linkedin\.com/[^\s]+',
        text,
        re.IGNORECASE
    )

    return match.group(0) if match else ""


# ---------------------------------
# Extract GitHub
# ---------------------------------

def extract_github(text):

    match = re.search(
        r'github\.com/[^\s]+',
        text,
        re.IGNORECASE
    )

    return match.group(0) if match else ""


# ---------------------------------
# Extract Name
# ---------------------------------

def extract_name(text):

    lines = text.split("\n")

    for line in lines:

        line = line.strip()

        if len(line) > 2 and len(line.split()) <= 4:
            return line

    return ""


# ---------------------------------
# Extract Skills
# ---------------------------------

def extract_skills(text):

    skills_found = []

    lower_text = text.lower()

    for category in SKILLS_DATABASE.values():

        for skill in category:

            if skill.lower() in lower_text:
                skills_found.append(skill)

    return sorted(list(set(skills_found)))


# ---------------------------------
# Parse Resume
# ---------------------------------

def parse_resume(pdf_path):

    text = extract_text_from_pdf(pdf_path)

    parsed_data = {

        "name": extract_name(text),

        "email": extract_email(text),

        "phone": extract_phone(text),

        "linkedin": extract_linkedin(text),

        "github": extract_github(text),

        "skills": extract_skills(text),

        "raw_text": text

    }

    return parsed_data