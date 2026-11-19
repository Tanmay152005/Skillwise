from pathlib import Path

from src.pipeline import analyze, analyze_texts

FIXTURE = Path(__file__).parent / "fixtures" / "good_resume.pdf"

JD = """Python Backend Developer

Requirements:
Strong Python, Django or FastAPI, PostgreSQL, Docker, AWS, REST APIs, Git

Nice to have:
Kubernetes, CI/CD, Redis, microservices
"""

GOOD = ("John Doe, john@example.com, 9876543210. Skills: Python, Django, PostgreSQL, Docker, AWS, Git, Redis. "
        "Experience: Built REST APIs and microservices at Acme. Education: B.Tech. Projects: CI/CD pipeline with Jenkins.")
REWORDED = ("Jane Roe, jane@example.com, 9876543210. Skills: Python, Django, Postgres, Docker, Amazon Web Services, "
            "GitHub, RESTful APIs, K8s. Experience: Designed backend services. Education: B.E. Projects: database tuning.")
UNRELATED = ("Sam Lee, sam@example.com, 9876543210. Skills: Photoshop, Illustrator, branding. Experience: Graphic "
             "designer for 5 years. Education: BFA. Projects: logo design for retail clients.")


def score(resume):
    return analyze_texts(resume, JD)["result"]["overall"]


def test_good_fit_scores_high():
    assert 60 <= score(GOOD) <= 90


def test_reworded_skills_still_score_well():
    assert 40 <= score(REWORDED) <= 75


def test_unrelated_resume_scores_low():
    assert score(UNRELATED) <= 15


def test_scores_are_in_the_right_order():
    assert score(GOOD) > score(REWORDED) > score(UNRELATED)


def test_full_pdf_analysis_without_ai():
    with open(FIXTURE, "rb") as f:
        analysis = analyze(f, JD, use_ai=False)

    assert 60 <= analysis["result"]["overall"] <= 75
    assert analysis["result"]["required_found"] == 7
    assert analysis["missing_required"] == ["fastapi"]
    assert analysis["missing_nice"] == ["kubernetes"]
    assert analysis["feedback"]["source"] == "off"


def test_job_description_without_skills_does_not_crash():
    analysis = analyze_texts(GOOD, "We need a friendly and hard-working team member")
    assert analysis["result"]["no_skills_detected"] is True