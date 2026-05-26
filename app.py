import streamlit as st
from PyPDF2 import PdfReader
from skills import skills
import matplotlib.pyplot as plt
# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.title("AI Resume Analyzer")


# Title
st.title("📄 AI Resume Analyzer")

# Upload PDF
uploaded_file = st.file_uploader(
    "Upload Your Resume (PDF)",
    type=["pdf"]
)

# Job Description Input
job_description = st.text_area(
    "Paste Job Description"
)

# Process Resume
if uploaded_file is not None:

    # Read PDF
    pdf = PdfReader(uploaded_file)

    text = ""

    for page in pdf.pages:
        text += page.extract_text()

    # Convert to lowercase
    resume_text = text.lower()

    # Show Resume Text
    st.subheader("📌 Extracted Resume Text")

    with st.expander("View Extracted Resume Text"):
        st.write(resume_text)

    # Find Resume Skills
    found_skills = []

    for skill in skills:
        if skill.lower() in resume_text:
            found_skills.append(skill)

    # Display Detected Skills
    st.subheader("✅ Detected Skills")

    if found_skills:

        for skill in found_skills:
            st.success(skill)

    else:
        st.warning("No skills detected")

    # ATS Score
    ats_score = int(
        (len(found_skills) / len(skills)) * 100
    )

    st.subheader("📊 ATS Score")

    st.metric(
        "ATS Score",
        f"{ats_score}%"
    )

    st.progress(ats_score / 100)

    # Missing Skills
    missing_skills = []

    for skill in skills:
        if skill not in found_skills:
            missing_skills.append(skill)

    st.subheader("❌ Missing Skills")

    for skill in missing_skills:
        st.error(skill)

    # Suggestions
    st.subheader("💡 Suggestions")

    if ats_score >= 70:
        st.success(
            "Great Resume! Your ATS score is strong."
        )

    elif ats_score >= 40:
        st.warning(
            "Good Resume, but adding more technical skills can improve it."
        )

    else:
        st.error(
            "Resume needs improvement. Add more relevant technical skills."
        )

    # =========================
    # Job Description Matching
    # =========================

    if job_description:

        jd_skills = []

        for skill in skills:
            if skill.lower() in job_description.lower():
                jd_skills.append(skill)

        matched = []

        for skill in found_skills:
            if skill in jd_skills:
                matched.append(skill)

        if len(jd_skills) > 0:

            match_score = int(
                (len(matched) / len(jd_skills)) * 100
            )

        else:
            match_score = 0

        # Show Match Score
        st.subheader("🎯 Job Match Score")

        st.metric(
            "Match Score",
            f"{match_score}%"
        )

        st.progress(match_score / 100)

        # Matching Skills
        st.subheader("✅ Matching Skills")

        if matched:

            for skill in matched:
                st.success(skill)

        else:
            st.warning(
                "No matching skills found"
            )
        # Pie Chart
        matched_count = len(matched)
        missing_count = len(jd_skills) - len(matched)

        fig, ax = plt.subplots(figsize=(5,5))

        # Handle full match case
        if missing_count == 0:
            labels = ["Matched"]
            sizes = [matched_count]
        else:
            labels = ["Matched", "Missing"]
            sizes = [matched_count, missing_count]

        ax.pie(
            sizes,
            labels=labels,
            autopct="%1.1f%%",
            startangle=90,
            wedgeprops=dict(width=0.4)
            )

        ax.set_title("Skills Match Analysis")

        st.subheader("📊 Skills Match Chart")
        st.pyplot(fig)

# Footer
st.markdown("---")
st.markdown("🚀 Built by Veerendra Challa")