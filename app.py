import streamlit as st
from resume_parser import extract_text
from skill_extractor import extract_skills
from ats_calculator import calculate_ats_score
from job_recommender import recommend_jobs
from resume_suggestions import get_resume_suggestions

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

# -----------------------------
# Sidebar
# -----------------------------
st.sidebar.title("🤖 AI Resume Analyzer")

st.sidebar.info(
    """
This application analyzes your resume and provides:

✅ ATS Score
✅ Skill Extraction
✅ Job Recommendations
✅ Resume Improvement Suggestions
"""
)

# -----------------------------
# Main Title
# -----------------------------
st.title("🤖 AI Resume Analyzer")
st.header("📄 Upload Your Resume")

st.write(
    "Upload your resume and get skill analysis, ATS score, job recommendations, and improvement suggestions."
)

# -----------------------------
# File Upload
# -----------------------------
uploaded_file = st.file_uploader("Choose a Resume", type=["pdf"])

if uploaded_file:

    st.success("✅ Resume Uploaded Successfully!")

    st.write("**File Name:**", uploaded_file.name)
    st.write("**File Size:**", uploaded_file.size, "bytes")

    # -----------------------------
    # Extract Resume Text
    # -----------------------------
    resume_text = extract_text(uploaded_file)

    with st.expander("📄 View Extracted Resume Text"):
        st.write(resume_text)

    # -----------------------------
    # Extract Skills
    # -----------------------------
    skills = extract_skills(resume_text)

    # -----------------------------
    # ATS Calculation
    # -----------------------------
    ats_score, matched_skills, missing_skills = calculate_ats_score(skills)

    # -----------------------------
    # Job Recommendations
    # -----------------------------
    recommended_jobs = recommend_jobs(skills)

    # -----------------------------
    # Resume Suggestions
    # -----------------------------
    suggestions = get_resume_suggestions(missing_skills)

    # -----------------------------
    # ATS Score
    # -----------------------------
    st.subheader("📊 ATS Score")

    st.metric(
        label="ATS Score",
        value=f"{ats_score:.2f}%"
    )

    st.progress(ats_score / 100)

    if ats_score >= 80:
        st.success("🎉 Excellent Resume! Your ATS score is very good.")
    elif ats_score >= 60:
        st.warning("👍 Good Resume! You can improve it further.")
    else:
        st.error("⚠️ Low ATS Score! Add more relevant skills.")

    # -----------------------------
    # Resume Statistics
    # -----------------------------
    st.subheader("📈 Resume Statistics")

    stat1, stat2, stat3 = st.columns(3)

    with stat1:
        st.metric("Skills Found", len(skills))

    with stat2:
        st.metric("Matched Skills", len(matched_skills))

    with stat3:
        st.metric("Missing Skills", len(missing_skills))

    # -----------------------------
    # Extracted Skills
    # -----------------------------
    st.subheader("🛠 Extracted Skills")

    col1, col2 = st.columns(2)

    half = (len(skills) + 1) // 2

    with col1:
        for skill in skills[:half]:
            st.write(f"✅ {skill}")

    with col2:
        for skill in skills[half:]:
            st.write(f"✅ {skill}")

    # -----------------------------
    # Matched Skills
    # -----------------------------
    st.subheader("✅ Matched Skills")

    if matched_skills:
        for skill in sorted(matched_skills):
            st.write(f"✅ {skill}")
    else:
        st.info("No matched skills found.")

    # -----------------------------
    # Missing Skills
    # -----------------------------
    st.subheader("❌ Missing Skills")

    if missing_skills:
        for skill in sorted(missing_skills):
            st.write(f"❌ {skill}")
    else:
        st.success("🎉 No missing skills!")

    # -----------------------------
    # Recommended Jobs
    # -----------------------------
    st.subheader("💼 Recommended Jobs")

    if recommended_jobs:
        for job in recommended_jobs:
            st.write(f"💼 {job}")
    else:
        st.info("No job recommendations available.")

    # -----------------------------
    # Resume Improvement Suggestions
    # -----------------------------
    st.subheader("💡 Resume Improvement Suggestions")

    if suggestions:
        for suggestion in suggestions:
            st.write(f"👉 {suggestion}")
    else:
        st.success("🎉 Excellent! No improvement suggestions.")