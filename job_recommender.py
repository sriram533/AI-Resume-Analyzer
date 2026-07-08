JOB_DATABASE = {
    "Python": [
        "Python Developer",
        "Backend Developer",
        "Automation Engineer"
    ],

    "Java": [
        "Java Developer",
        "Backend Developer"
    ],

    "SQL": [
        "Data Analyst",
        "Database Developer"
    ],

    "React": [
        "Frontend Developer",
        "React Developer"
    ],

    "AWS": [
        "Cloud Engineer",
        "DevOps Engineer"
    ],

    "Docker": [
        "DevOps Engineer"
    ],

    "Git": [
        "Software Engineer"
    ],

    "HTML": [
        "Web Developer"
    ],

    "CSS": [
        "Frontend Developer"
    ],

    "JavaScript": [
        "Frontend Developer",
        "Full Stack Developer"
    ]
}
def recommend_jobs(found_skills):

    recommended_jobs = []

    for skill in found_skills:

        if skill in JOB_DATABASE:

            recommended_jobs.extend(JOB_DATABASE[skill])

    return list(set(recommended_jobs))