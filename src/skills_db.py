# Skills grouped by category. Always write skills in lowercase here.
SKILL_CATEGORIES = {
    "Programming Languages": [
        "python", "java", "c", "c++", "c#", "javascript", "typescript",
        "sql", "kotlin", "swift", "php", "ruby", "rust", "bash"
    ],

    "Frontend": [
        "html", "css", "react", "next.js", "tailwind", "bootstrap",
        "angular", "vue", "redux", "sass"
    ],

    "Backend": [
        "node.js", "express.js", "fastapi", "django", "flask", "spring boot",
        "rest api", "graphql", "microservices", "grpc", ".net", "laravel", "nestjs"
    ],

    "Database": [
        "mysql", "postgresql", "mongodb", "sqlite", "oracle", "redis",
        "sql server", "dynamodb", "elasticsearch", "cassandra", "firebase"
    ],

    "Cloud/DevOps": [
        "aws", "aws lambda", "azure", "gcp", "docker", "kubernetes",
        "github actions", "jenkins", "terraform", "ci/cd", "ansible",
        "nginx", "helm", "prometheus", "grafana"
    ],

    "AI/ML & Data": [
        "machine learning", "deep learning", "nlp",
        "tensorflow", "pytorch", "scikit-learn",
        "pandas", "numpy", "matplotlib", "spark", "kafka", "airflow",
        "power bi", "tableau", "excel", "llm", "langchain",
        "hugging face", "opencv", "xgboost"
    ],

    "Core CS": [
        "data structures", "algorithms", "oop",
        "operating systems", "dbms", "computer networks"
    ],

    "Testing & Process": [
        "pytest", "junit", "selenium", "unit testing", "agile", "scrum"
    ],

    "Tools": [
        "git", "github", "postman", "linux", "jira"
    ]
}

# Other ways people write the same skill. Left side = official name (lowercase).
SKILL_ALIASES = {
    "javascript": ["js"],
    "python": ["py"],
    "node.js": ["node", "nodejs", "node js"],
    "express.js": ["express.js", "expressjs", "express js"],
    "postgresql": ["postgres"],
    "kubernetes": ["k8s"],
    "machine learning": ["ml"],
    "aws": ["amazon web services"],
    "react": ["react.js", "reactjs"],
    "next.js": ["nextjs"],
    "scikit-learn": ["sklearn", "scikit learn"],
    "mongodb": ["mongo"],
    "ci/cd": ["cicd", "ci cd"],
    "oop": ["object oriented", "object-oriented"],
    "c++": ["cpp"],
    "rest api": ["rest apis", "restful api", "restful apis"],
    "microservices": ["microservice"],
    "unit testing": ["unit tests", "unit test"],
    "excel": ["ms excel", "microsoft excel"],
    "spark": ["apache spark", "pyspark"],
    "power bi": ["powerbi"],
    "tailwind": ["tailwind css", "tailwindcss"],
    "github actions": ["github action"],
    "data structures": ["data structure", "dsa"],
    "algorithms": ["algorithm"],
}

# Skills that are also normal English words. These are matched ONLY with
# the exact capital letters written here (so "excel in sales" is ignored).
CASE_SENSITIVE_SKILLS = {
    "c": "C",
    "express.js": "Express",
    "excel": "Excel",
    "spark": "Spark",
    "swift": "Swift",
    "ruby": "Ruby",
    "rust": "Rust",
}

# How a skill is shown on screen (anything not listed is auto-capitalized).
DISPLAY_NAMES = {
    "c": "C", "c++": "C++", "c#": "C#", "sql": "SQL", "php": "PHP",
    "html": "HTML", "css": "CSS", "sass": "Sass", "javascript": "JavaScript",
    "typescript": "TypeScript", "next.js": "Next.js", "node.js": "Node.js",
    "express.js": "Express.js", "fastapi": "FastAPI", "nestjs": "NestJS",
    "rest api": "REST API", "graphql": "GraphQL", "grpc": "gRPC", ".net": ".NET",
    "mysql": "MySQL", "postgresql": "PostgreSQL", "mongodb": "MongoDB",
    "sqlite": "SQLite", "sql server": "SQL Server", "dynamodb": "DynamoDB",
    "aws": "AWS", "aws lambda": "AWS Lambda", "gcp": "GCP",
    "ci/cd": "CI/CD", "github actions": "GitHub Actions", "github": "GitHub",
    "nlp": "NLP", "llm": "LLM", "oop": "OOP", "dbms": "DBMS",
    "tensorflow": "TensorFlow", "pytorch": "PyTorch", "scikit-learn": "scikit-learn",
    "numpy": "NumPy", "opencv": "OpenCV", "xgboost": "XGBoost",
    "langchain": "LangChain", "hugging face": "Hugging Face",
    "power bi": "Power BI", "junit": "JUnit", "pytest": "pytest",
    "spring boot": "Spring Boot", "bash": "Bash",
}