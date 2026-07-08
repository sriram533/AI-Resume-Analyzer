SUGGESTIONS = {
    "Python": "Build more Python projects and highlight them in your resume.",
    "SQL": "Learn SQL and build a database project.",
    "Git": "Use Git regularly and upload your projects to GitHub.",
    "AWS": "Learn AWS cloud basics and deploy a small application.",
    "Docker": "Learn Docker to package and deploy applications.",
    "React": "Build responsive frontend projects using React."
}
def get_resume_suggestions(missing_skills):

    suggestions = []

    for skill in missing_skills:

        if skill in SUGGESTIONS:
            suggestions.append(SUGGESTIONS[skill])

    return suggestions