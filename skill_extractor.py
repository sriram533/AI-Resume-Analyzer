
SKILLS = [
    "Python",
    "Java",
    "SQL",
    "AWS",
    "HTML",
    "CSS",
    "JavaScript",
    "C",
    "C++",
    "React",
    "Node.js",
    "MongoDB",
    "Git",
    "Docker"
]
def extract_skills(resume_text):
    found_skills=[]
    for skill in SKILLS:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)
    return found_skills