from ai.resume_parser import extract_skills

resume = open("data/resume.txt").read()

skills = extract_skills(resume)

def score_job(description):

    score = 0

    for skill in skills:
        if skill in description.lower():
            score += 20

    return min(score,100)
