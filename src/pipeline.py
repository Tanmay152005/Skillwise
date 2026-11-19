from src.parser import extract_text_from_pdf
from src.resume_validator import is_resume
from src.preprocess import preprocess_text
from src.vectorizer import get_tfidf_vectors
from src.similarity import calculate_similarity
from src.skill_extractor import (
    extract_skills, extract_jd_skills, categorize_skills, display_name
)
from src.scoring import calculate_match
from src.gemini_service import get_resume_feedback


def analyze_texts(resume_text, jd_text):
    """Score and skills only (no PDF reading, no AI). Easy to test."""
    # Wording similarity uses the cleaned text
    clean_resume = preprocess_text(resume_text)
    clean_jd = preprocess_text(jd_text)
    resume_vec, jd_vec = get_tfidf_vectors(clean_resume, clean_jd)
    wording_similarity = calculate_similarity(resume_vec, jd_vec)

    # Skills use the ORIGINAL text
    jd_required, jd_nice = extract_jd_skills(jd_text)
    resume_skills = extract_skills(resume_text)
    resume_set = set(resume_skills)

    matched = sorted(s for s in jd_required + jd_nice if s in resume_set)
    missing_required = sorted(s for s in jd_required if s not in resume_set)
    missing_nice = sorted(s for s in jd_nice if s not in resume_set)

    return {
        "result": calculate_match(jd_required, jd_nice, resume_skills, wording_similarity),
        "matched_skills": matched,
        "missing_required": missing_required,
        "missing_nice": missing_nice,
        "categorized_matched": categorize_skills(matched),
        "categorized_missing_required": categorize_skills(missing_required),
        "categorized_missing_nice": categorize_skills(missing_nice),
    }


def analyze(resume_file, jd_text, use_ai=True):
    """Full analysis of an uploaded PDF. Raises ValueError with a user-friendly message."""
    resume_text = extract_text_from_pdf(resume_file)

    if not is_resume(resume_text):
        raise ValueError(
            "Uploaded document does not appear to be a valid resume. "
            "Please upload a proper resume PDF."
        )

    analysis = analyze_texts(resume_text, jd_text)

    all_missing = analysis["missing_required"] + analysis["missing_nice"]
    if all_missing:
        analysis["feedback"] = get_resume_feedback(
            resume_text,
            jd_text,
            [display_name(s) for s in analysis["matched_skills"]],
            [display_name(s) for s in all_missing],
            use_ai=use_ai,
        )
    else:
        analysis["feedback"] = {
            "text": "✅ Your resume is already well aligned with the job description.",
            "source": "none",
            "error": None,
        }

    return analysis