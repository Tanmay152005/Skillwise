import streamlit as st

from src.parser import extract_text_from_pdf
from src.preprocess import preprocess_text
from src.vectorizer import get_tfidf_vectors
from src.similarity import calculate_similarity
from src.skill_extractor import (
    extract_skills, extract_jd_skills, categorize_skills, compare_skills, display_name
)
from src.scoring import calculate_match
from src.resume_validator import is_resume
from src.gemini_service import get_resume_feedback

MAX_FILE_MB = 5

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")

st.title("📄 AI Resume Analyzer")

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

    if not jd_text or not uploaded_file:
        st.warning("Please provide both Resume and Job Description")

    elif uploaded_file.size > MAX_FILE_MB * 1024 * 1024:
        st.error(f"File is too large. Please upload a PDF under {MAX_FILE_MB} MB.")

    else:
        try:
            # Step 1: Extract Resume Text (straight from the uploaded file)
            resume_text = extract_text_from_pdf(uploaded_file)

            # Step 1.5: Validate Resume
            if not is_resume(resume_text):
                st.error("Uploaded document does not appear to be a valid resume. Please upload a proper resume PDF.")
                st.stop()

            # Step 2: Preprocess Text (used only for the wording similarity)
            clean_resume = preprocess_text(resume_text)
            clean_jd = preprocess_text(jd_text)

            # Step 3: TF-IDF Vectorization
            resume_vec, jd_vec = get_tfidf_vectors(clean_resume, clean_jd)

            # Step 4: Wording similarity (0 to 1)
            score = calculate_similarity(resume_vec, jd_vec)

            # Step 5: Skill Extraction (uses the ORIGINAL text)
            jd_required, jd_nice = extract_jd_skills(jd_text)
            jd_skills = jd_required + jd_nice
            resume_skills = extract_skills(resume_text)

            result = calculate_match(jd_required, jd_nice, resume_skills, score)

            matched_skills, missing_skills = compare_skills(jd_skills, resume_skills)

            categorized_matched = categorize_skills(matched_skills)
            categorized_missing = categorize_skills(missing_skills)

            # Step 6: AI feedback
            if missing_skills:
                with st.spinner("Getting AI suggestions..."):
                    feedback = get_resume_feedback(
                        resume_text,
                        jd_text,
                        [display_name(s) for s in matched_skills],
                        [display_name(s) for s in missing_skills],
                        use_ai=use_ai,
                    )
            else:
                feedback = {
                    "text": "✅ Your resume is already well aligned with the job description.",
                    "source": "none",
                    "error": None,
                }

            # -------- OUTPUT --------

            st.subheader("📊 Match Score")
            st.progress(result["overall"])
            st.write(f"**Overall Match: {result['overall']}%**")

            if result["no_skills_detected"]:
                st.warning("No known skills were found in this job description, so the score is based on wording similarity only.")
            else:
                st.write(f"Required skills matched: {result['required_found']} of {result['required_total']}")
                if result["nice_total"] > 0:
                    st.write(f"Nice-to-have skills matched: {result['nice_found']} of {result['nice_total']}")
                st.write(f"Skill match: {result['skill_score']}%  |  Wording similarity: {result['wording_similarity']}%")

            st.subheader("✅ Matched Skills")
            if categorized_matched:
                for category, skills in categorized_matched.items():
                    formatted_skills = [display_name(skill) for skill in skills]
                    st.write(f"**{category}:** {', '.join(formatted_skills)}")
            else:
                st.warning("No matched skills detected.")

            st.subheader("❌ Missing Skills")
            if categorized_missing:
                for category, skills in categorized_missing.items():
                    formatted_skills = [display_name(skill) for skill in skills]
                    st.write(f"**{category}:** {', '.join(formatted_skills)}")
            else:
                st.success("No major skills missing 🎉")

            st.subheader("🤖 Suggestions")
            if feedback["source"] == "fallback":
                st.info("AI suggestions are unavailable right now. Showing general tips instead.")
            elif feedback["source"] == "off":
                st.caption("AI suggestions are turned off. Showing general tips.")

            st.write(feedback["text"])

            if feedback["error"]:
                with st.expander("Technical details"):
                    st.write(feedback["error"])

        except ValueError as e:
            # These messages are written for the user (bad PDF, scanned PDF, etc.)
            st.error(str(e))

        except Exception as e:
            st.error(f"Something went wrong: {e}")