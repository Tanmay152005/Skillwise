from src.preprocess import preprocess_text
from src.vectorizer import get_tfidf_vectors
from src.similarity import calculate_similarity
from src.skill_extractor import extract_skills, extract_jd_skills
from src.scoring import calculate_match

JD = """Python Backend Developer

Requirements:
Strong Python, Django or FastAPI, PostgreSQL, Docker, AWS, REST APIs, Git

Nice to have:
Kubernetes, CI/CD, Redis, microservices
"""

RESUMES = {
    "1 good fit": "John Doe, john@example.com, 9876543210. Skills: Python, Django, PostgreSQL, Docker, AWS, Git, Redis. Experience: Built REST APIs and microservices at Acme. Education: B.Tech. Projects: CI/CD pipeline with Jenkins.",
    "2 reworded": "Jane Roe, jane@example.com, 9876543210. Skills: Python, Django, Postgres, Docker, Amazon Web Services, GitHub, RESTful APIs, K8s. Experience: Designed backend services. Education: B.E. Projects: database tuning.",
    "3 unrelated": "Sam Lee, sam@example.com, 9876543210. Skills: Photoshop, Illustrator, branding. Experience: Graphic designer for 5 years. Education: BFA. Projects: logo design for retail clients.",
}

required, nice = extract_jd_skills(JD)

for name, text in RESUMES.items():
    resume_vec, jd_vec = get_tfidf_vectors(preprocess_text(text), preprocess_text(JD))
    similarity = calculate_similarity(resume_vec, jd_vec)
    result = calculate_match(required, nice, extract_skills(text), similarity)
    print(name, "->", result["overall"], "%",
          f"(required {result['required_found']}/{result['required_total']},",
          f"nice {result['nice_found']}/{result['nice_total']})")

print("No-skills job description ->", calculate_match([], [], ["python"], 0.2))