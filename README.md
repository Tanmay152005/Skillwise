# 📄 Skillwise

**Find the skills your resume is missing.**

Skillwise compares your resume (PDF) with a job description and shows you how well they match: a score, the skills you have, the ones you're missing, and AI-written tips to improve your resume. It's a resume and job description analyzer built with Python and Streamlit.


![Home screen](screenshots/home.png)
![Match score and skills](screenshots/results.png)
![AI suggestions](screenshots/suggestions.png)

## Features

- **PDF resume upload** (up to 5 MB, first 10 pages), with a check that the file looks like a real resume
- **Skill detection** for about 100 tech skills in 9 categories, including alternative names (for example "Postgres" = PostgreSQL, "k8s" = Kubernetes)
- **Required vs nice-to-have skills**, read from the job description
- **Match score with a breakdown:** skill coverage and wording similarity
- **AI suggestions** from Google Gemini: top gaps, before/after rewrite examples and formatting tips. If the AI is busy, the app retries; if it still fails, it shows general tips and tells you why

## Try it

Use the files in the [`examples/`](examples/) folder:

1. Paste the text from `examples/sample_jd.txt` into the job description box
2. Upload `examples/John_Doe_Resume.pdf`
3. Click **Analyze Resume**

You should get an overall match of about 65%, with 7 of 8 required skills matched. FastAPI and Kubernetes are reported as missing.

## How the score works

Overall score = **70% skill match + 30% wording similarity**.

- **Skill match:** each required skill is worth 2 points and each nice-to-have skill 1 point. For example, 7 of 8 required and 3 of 4 nice-to-have skills give a skill match of 85%.
- **Wording similarity:** TF-IDF and cosine similarity (scikit-learn) on the cleaned text of the resume and the job description.

The score is a guide for improving your resume, not a hiring decision.

## Tech stack

Python | Streamlit | spaCy | scikit-learn | pypdf | Google Gemini API | pytest

## Run it on your computer

Requires Python 3.11.9

```bash
git clone https://github.com/Tanmay152005/AI-Resume-Analyzer.git
cd AI-Resume-Analyzer
python -m venv .venv

# Windows:   .venv\Scripts\activate
# Mac/Linux: source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

Everything except the AI suggestions works locally with no extra setup. The AI suggestions are available in the live demo. When you run the app locally, it shows general improvement tips instead.

## Run the tests

```bash
pip install pytest
pytest -q
```

## Project structure

```
app.py                  Streamlit screen
src/
  pipeline.py           Runs the whole analysis
  parser.py             Reads text from the PDF
  resume_validator.py   Checks the file looks like a resume
  skills_db.py          Skill list, alternative names, display names
  skill_extractor.py    Finds skills (whole-word matching), splits required / nice-to-have
  preprocess.py         Cleans text for the wording similarity
  vectorizer.py         TF-IDF
  similarity.py         Cosine similarity
  scoring.py            Combines skills and wording into the score
  gemini_service.py     AI suggestions with retries and a fallback
tests/                  pytest tests and a sample PDF
examples/               Sample resume and job description to try
scripts/test_llm.py     Quick check of the AI connection
screenshots/            Images used in this README
.streamlit/config.toml  Upload size limit (5 MB)
```

## Limitations

- Only text-based PDFs work. Scanned or image-only PDFs are rejected with a message
- English resumes and job descriptions only
- The skill list is focused on tech roles (about 100 skills). Skills outside it are ignored
- Matching is keyword-based, so a skill described in other words ("built containers") is not detected
- "Django or FastAPI" counts as two required skills, so a resume with only one of them loses points
- "GitHub" and "Git" are treated as different skills
- Nice-to-have skills are found by words such as "nice to have", "preferred" or "plus", up to the next blank line
- Multi-column PDF templates can be read in a jumbled order
- AI suggestions can vary between runs and may be wrong, so check them before using them
- If the AI service is unavailable or busy, the app shows general tips instead

## Privacy

The app does not save uploaded files. When "Use AI suggestions" is ticked, the resume text is sent to Google's Gemini API to generate the tips. Untick it to keep the text on the server. For the public demo, please use a sample resume, not one with personal details.

## Roadmap

- Compare meaning instead of exact words, using embeddings
- Let the AI find skills for any field, not just tech
- Support Word (.docx) resumes and scanned PDFs (OCR)
- Rank several resumes against one job description