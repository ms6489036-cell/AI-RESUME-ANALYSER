import streamlit as st
import re
import io

st.set_page_config(page_title="AI Resume Analyzer", page_icon="📄")

SKILLS = [
    "python", "java", "c++", "html", "css", "javascript",
    "react", "sql", "mysql", "machine learning",
    "data analytics", "data analysis", "pandas", "numpy",
    "power bi", "excel", "git", "github", "flask", "django"
]

def analyse_resume(resume_text, job_description=""):
    text = resume_text.lower()
    skills = [s for s in SKILLS if s in text]

    required = [s for s in SKILLS if s in job_description.lower()] if job_description else SKILLS[:10]
    matched = [s for s in required if s in skills]
    missing = [s for s in required if s not in skills]

    score = round(len(matched) / len(required) * 100) if required else 0

    return {
        "score": score,
        "skills": skills,
        "matched_skills": matched,
        "missing_skills": missing,
        "suggestions": ["Improve missing skills: " + ", ".join(missing)] if missing else ["Good resume! Keep improving."]
    }

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and analyze your skills.")

uploaded_file = st.file_uploader("Upload Resume", type=["txt", "pdf"])

job_description = st.text_area("Paste Job Description")

if st.button("Analyze Resume"):
    if uploaded_file is None:
        st.warning("Please upload your resume.")
    else:
        try:
            if uploaded_file.name.endswith(".txt"):
                resume_text = uploaded_file.getvalue().decode("utf-8", errors="ignore")
            else:
                from pypdf import PdfReader
                reader = PdfReader(io.BytesIO(uploaded_file.getvalue()))
                resume_text = " ".join(page.extract_text() or "" for page in reader.pages)

            result = analyse_resume(resume_text, job_description)

            st.success("Analysis completed!")
            st.metric("Resume Score", str(result["score"]) + "%")
            st.subheader("Detected Skills")
            st.write(result["skills"])
            st.subheader("Matched Skills")
            st.write(result["matched_skills"])
            st.subheader("Missing Skills")
            st.write(result["missing_skills"])
            st.subheader("Suggestions")
            st.write(result["suggestions"])

        except Exception as e:
            st.error(str(e))