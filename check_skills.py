from src.skill_extractor import extract_skills, extract_jd_skills, display_name

def check(label, got, want):
    print("OK  " if got == want else "FAIL", label, "" if got == want else got)

check("experience", extract_skills("experience"), [])
check("javascript is not java", extract_skills("We use JavaScript"), ["javascript"])
check("github is not git", extract_skills("We use GitHub"), ["github"])
check("loop is not oop", extract_skills("a loop of tasks"), [])
check("aws etc", extract_skills("AWS, Kubernetes, Node.js, Next.js, Jenkins"),
      ["aws", "jenkins", "kubernetes", "next.js", "node.js"])
check("aliases", extract_skills("Postgres and REST APIs"), ["postgresql", "rest api"])
check("languages", extract_skills("Python, C++, C#, Java"), ["c#", "c++", "java", "python"])
check("excel as a verb", extract_skills("You will excel in a team"), [])
check("rest of the team", extract_skills("the rest of the team"), [])

jd = """Python Backend Developer

Requirements:
Strong Python, Django or FastAPI, PostgreSQL, Docker, AWS, REST APIs, Git

Nice to have:
Kubernetes, CI/CD, Redis, microservices
"""
required, nice = extract_jd_skills(jd)
check("8 required skills", len(required), 8)
check("4 nice-to-have skills", len(nice), 4)
check("display name", display_name("aws"), "AWS")