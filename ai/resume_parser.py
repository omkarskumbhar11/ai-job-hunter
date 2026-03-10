def extract_skills(text):

    skills = ["linux","docker","kubernetes","jenkins","aws","GCP", "Azure", "IT support", "Cloud"]

    found = []

    for skill in skills:
        if skill in text.lower():
            found.append(skill)

    return found
