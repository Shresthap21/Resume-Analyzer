import re
from data.skills import SKILLS

def extract_skills(text: str) -> list:
    text = text.lower()
    found_skills = set()

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text):
            found_skills.add(skill)
    return list(found_skills)