import logging

import streamlit as st

from src.pipeline import analyze
from src.skill_extractor import display_name
from src.scoring import REQUIRED_WEIGHT, NICE_WEIGHT, SKILLS_SHARE, WORDING_SHARE

logger = logging.getLogger(__name__)

MAX_FILE_MB = 5
MIN_JD_WORDS = 30


def show_skill_groups(categorized):
    for category, skills in categorized.items():
        names = [display_name(skill) for skill in skills]
        st.write(f"**{category}:** {', '.join(names)}")

st.set_page_config(page_title="Skillwise", layout="wide")

st.title("📄 Skillwise")
st.caption("Find the skills your resume is missing.")

with st.expander("How the score works"):
    st.write(
        f"The overall score is **{int(SKILLS_SHARE * 100)}% skill match** and "
        f"**{int(WORDING_SHARE * 100)}% wording similarity**."
    )
    st.write(
        f"Skill match counts each required skill {REQUIRED_WEIGHT} points and each "
        f"nice-to-have skill {NICE_WEIGHT} point. Wording similarity measures how much "
        "the resume and the job description use the same words and phrases."
    )
    st.caption("The score is a guide to help you improve your resume, not a hiring decision.")

# Layout
col1, col2 = st.columns(2)

with col1:
    st.subheader("Job Description")
    jd_text = st.text_area("Paste Job Description here", height=300)

with col2:
    st.subheader("Upload Resume")
    uploaded_file = st.file_uploader("Upload PDF Resume", type=["pdf"])

use_ai = st.checkbox(
    "Use AI suggestions (resume text is sent to Google's Gemini API)",
    value=True,
)

if st.button("Analyze Resume"):
    st.session_state.pop("analysis", None)   # remove the previous result

    if not jd_text or not uploaded_file:
        st.warning("Please provide both Resume and Job Description")

    elif uploaded_file.size > MAX_FILE_MB * 1024 * 1024:
        st.error(f"File is too large. Please upload a PDF under {MAX_FILE_MB} MB.")

    else:
        if len(jd_text.split()) < MIN_JD_WORDS:
            st.warning("This job description is very short, so the results may not be accurate.")

        try:
            with st.spinner("Analyzing your resume..."):
                st.session_state["analysis"] = analyze(uploaded_file, jd_text, use_ai)

        except ValueError as e:
            # These messages are written for the user (bad PDF, not a resume, etc.)
            st.error(str(e))

        except Exception:
            logger.exception("Analysis failed")
            st.error("Something went wrong while analyzing. Please try again or use a different file.")

# -------- OUTPUT (shown from saved results, so it stays on screen) --------
analysis = st.session_state.get("analysis")

if analysis:
    result = analysis["result"]

    st.subheader("📊 Match Score")
    st.progress(result["overall"])

    m1, m2, m3 = st.columns(3)
    m1.metric("Overall match", f"{result['overall']}%")

    if result["no_skills_detected"]:
        m2.metric("Required skills", "n/a")
        m3.metric("Wording similarity", f"{result['wording_similarity']}%")
        st.warning("No known skills were found in this job description, so the score is based on wording similarity only.")
    else:
        m2.metric("Required skills", f"{result['required_found']} of {result['required_total']}")
        m3.metric("Wording similarity", f"{result['wording_similarity']}%")
        if result["nice_total"] > 0:
            st.caption(
                f"Nice-to-have skills matched: {result['nice_found']} of {result['nice_total']}  |  "
                f"Skill match: {result['skill_score']}%"
            )

    st.subheader("✅ Matched Skills")
    if analysis["categorized_matched"]:
        show_skill_groups(analysis["categorized_matched"])
    else:
        st.warning("No matched skills detected.")

    st.subheader("❌ Missing Required Skills")
    if analysis["categorized_missing_required"]:
        show_skill_groups(analysis["categorized_missing_required"])
    else:
        st.success("No required skills missing 🎉")

    if analysis["categorized_missing_nice"]:
        st.subheader("➕ Missing Nice-to-have Skills")
        show_skill_groups(analysis["categorized_missing_nice"])

    feedback = analysis["feedback"]

    st.subheader("🤖 Suggestions")
    if feedback["source"] == "fallback":
        st.info("AI suggestions are unavailable right now. Showing general tips instead.")
    elif feedback["source"] == "off":
        st.caption("AI suggestions are turned off. Showing general tips.")

    st.write(feedback["text"])

    if feedback["error"]:
        with st.expander("Technical details"):
            st.write(feedback["error"])
