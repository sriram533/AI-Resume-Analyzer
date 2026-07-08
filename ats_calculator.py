REQUIRED_SKILLS = {
    "Python",
    "SQL",
    "Git",
    "AWS",
    "Docker",
    "React"
}

def calculate_ats_score(found_skills):

    matched_skills = REQUIRED_SKILLS & set(found_skills)

    missing_skills = REQUIRED_SKILLS - set(found_skills)

    matched_count = len(matched_skills)

    total_required = len(REQUIRED_SKILLS)

    ats_score = (matched_count / total_required) * 100

    return ats_score, matched_skills, missing_skills