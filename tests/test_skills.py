import pytest

from src.skill_extractor import extract_skills, extract_jd_skills, display_name


@pytest.mark.parametrize("text, expected", [
    ("experience", []),                                   # no hidden 'c'
    ("We use JavaScript", ["javascript"]),                # not 'java'
    ("We use GitHub", ["github"]),                        # not 'git'
    ("a loop of tasks", []),                              # not 'oop'
    ("AWS, Kubernetes, Node.js, Next.js, Jenkins",
     ["aws", "jenkins", "kubernetes", "next.js", "node.js"]),
    ("Postgres and REST APIs", ["postgresql", "rest api"]),   # aliases
    ("Python, C++, C#, Java", ["c#", "c++", "java", "python"]),
    ("You will excel in a team", []),                     # 'excel' as a verb
    ("the rest of the team", []),                         # 'rest' is not REST API
    ("Amazon Web Services and k8s", ["aws", "kubernetes"]),
    ("Built  REST  APIs and a CI/ CD pipeline", ["ci/cd", "rest api"]),  # PDF spacing
])
def test_extract_skills(text, expected):
    assert extract_skills(text) == expected


def test_capital_c_language_is_found():
    assert "c" in extract_skills("Skills: C, Python")


JD = """Python Backend Developer

Requirements:
Strong Python, Django or FastAPI, PostgreSQL, Docker, AWS, REST APIs, Git

Nice to have:
Kubernetes, CI/CD, Redis, microservices
"""


def test_required_and_nice_to_have_split():
    required, nice = extract_jd_skills(JD)
    assert len(required) == 8
    assert nice == ["ci/cd", "kubernetes", "microservices", "redis"]


def test_display_names():
    assert display_name("aws") == "AWS"
    assert display_name("mysql") == "MySQL"
    assert display_name("node.js") == "Node.js"