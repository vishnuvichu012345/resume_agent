def match_resume(resume_info, required_skills, min_experience):
    skill_match = len(set(resume_info["skills"]) & set(required_skills))
    exp_ok = False

    if resume_info["experience"]:
        try:
            years = int(''.join([c for c in resume_info["experience"] if c.isdigit()]))
            print("years",years)
            exp_ok = years >= min_experience
        except:
            pass

    score = skill_match + (2 if exp_ok else 0)
    return score
