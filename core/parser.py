import spacy

nlp = spacy.load("en_core_web_sm")

COMMON_SKILLS = [
    "Python", "Machine Learning", "SQL", "JavaScript", "React", "AWS",
    "Excel", "Java", "Node.js", "TensorFlow", "Django"
]

def extract_info(text: str) -> dict:
    doc = nlp(text)
    experience_years = None
    skills = []

    for ent in doc.ents:
        if "year" in ent.text.lower():
            experience_years = ent.text

    for skill in COMMON_SKILLS:
        if skill.lower() in text.lower():
            skills.append(skill)

    return {
        "experience": experience_years,
        "skills": list(set(skills))
    }
