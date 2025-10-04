import os
from core.extractor import extract_text_from_resume
from core.parser import extract_info
from core.matcher import match_resume
from core.ai_matcher import semantic_match

REQUIRED_SKILLS = ["Python", "Machine Learning", "SQL"]
MIN_EXPERIENCE = 2
JOB_DESCRIPTION = "Looking for a Machine Learning Engineer with strong Python, SQL, and model deployment experience."


def rank_resume(folder="resumes"):
    results=[]
    for file in os.listdir(folder):
        if file.endswith((".pdf",".docx")):
            path = os.path.join(folder,file)
            text = extract_text_from_resume(path)
            info =extract_info(text)
            base_score = match_resume(info,REQUIRED_SKILLS,MIN_EXPERIENCE)
            ai_score =semantic_match(text,JOB_DESCRIPTION)
            final_score =base_score +ai_score
            results.append((file,final_score,info))
    results.sort(key=lambda x:x[1],reverse=True)
    return results


if __name__ == "__main__":
    ranked =rank_resume()
    for file,score,info in ranked:
        print(f"{file}: Score={round(score, 2)} Skills={info['skills']}")

