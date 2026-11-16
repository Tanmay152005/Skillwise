# ---- Settings you can change ----
REQUIRED_WEIGHT = 2      # a required skill counts double
NICE_WEIGHT = 1          # a nice-to-have skill counts once
SKILLS_SHARE = 0.70      # 70% of the final score comes from skills
WORDING_SHARE = 0.30     # 30% comes from how similar the wording is
# ---------------------------------


def calculate_match(jd_required, jd_nice, resume_skills, wording_similarity):
    """
    jd_required        : list of required skills found in the job description
    jd_nice            : list of nice-to-have skills found in the job description
    resume_skills      : list of skills found in the resume
    wording_similarity : number from 0 to 1 (TF-IDF cosine similarity)
    """
    resume_set = set(resume_skills)

    required_found = len([s for s in jd_required if s in resume_set])
    nice_found = len([s for s in jd_nice if s in resume_set])

    # Keep the similarity between 0 and 1
    wording_similarity = max(0.0, min(1.0, wording_similarity))

    no_skills_detected = len(jd_required) == 0 and len(jd_nice) == 0

    if no_skills_detected:
        # Nothing to compare, so use the wording similarity alone
        skill_score = None
        overall = wording_similarity
    else:
        total_points = REQUIRED_WEIGHT * len(jd_required) + NICE_WEIGHT * len(jd_nice)
        earned_points = REQUIRED_WEIGHT * required_found + NICE_WEIGHT * nice_found
        skill_score = earned_points / total_points
        overall = SKILLS_SHARE * skill_score + WORDING_SHARE * wording_similarity

    return {
        "overall": max(0, min(100, round(overall * 100))),
        "skill_score": None if skill_score is None else round(skill_score * 100),
        "wording_similarity": round(wording_similarity * 100),
        "required_found": required_found,
        "required_total": len(jd_required),
        "nice_found": nice_found,
        "nice_total": len(jd_nice),
        "no_skills_detected": no_skills_detected,
    }