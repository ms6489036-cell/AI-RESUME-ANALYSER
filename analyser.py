import re

SKILLS = [
    "python", "java", "c", "c++", "html", "css",
    "javascript", "react", "sql", "mysql",
    "machine learning", "artificial intelligence",
    "data analytics", "data analysis", "pandas",
    "numpy", "power bi", "excel", "git",
    "github", "communication", "teamwork",
    "problem solving", "data structures",
    "flask", "django", "streamlit"
]

def clean_text(text):
    return re.sub(r"\s+", " ", text.lower()).strip()

def find_skills(text):
    text = clean_text(text)
    return [skill for skill in SKILLS if skill in text]

def analyse_resume(resume_text, job_description=""):
    resume_text = clean_text(resume_text)
    job_description = clean_text(job_description)

    skills = find_skills(resume_text)

    required = find_skills(job_description) if job_description else SKILLS[:10]

    matched = [s for s in required if s in skills]
    missing = [s for s in required if s not in skills]

    score = round(len(matched) / len(required) * 100) if required else 0

    suggestions = []
    if missing:
        suggestions.append("Improve these skills: " + ", ".join(missing))
    if len(resume_text) < 300:
        suggestions.append("Add more project and education details.")
    if not suggestions:
        suggestions.append("Good resume! Keep improving your skills.")

    return {
        "score": score,
        "skills": skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "suggestions": suggestions
    }