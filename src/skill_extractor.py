import re

from src.skills_db import (
    SKILL_CATEGORIES,
    SKILL_ALIASES,
    CASE_SENSITIVE_SKILLS,
    DISPLAY_NAMES,
)


def _make_pattern(term, case_sensitive=False):
    """Match `term` only as a whole word/phrase, never inside a longer word."""
    flags = 0 if case_sensitive else re.IGNORECASE
    return re.compile(r"(?<![\w+#.])" + re.escape(term) + r"(?![\w+#])", flags)


def _build_patterns():
    """Build the list of (official skill name, [patterns]) once at start-up."""
    patterns = []
    for skills in SKILL_CATEGORIES.values():
        for skill in skills:
            skill_patterns = []

            # The official name itself (skipped for words like "c" or "excel")
            if skill not in CASE_SENSITIVE_SKILLS:
                skill_patterns.append(_make_pattern(skill))
            else:
                skill_patterns.append(
                    _make_pattern(CASE_SENSITIVE_SKILLS[skill], case_sensitive=True)
                )

            # Other names for the same skill
            for alias in SKILL_ALIASES.get(skill, []):
                skill_patterns.append(_make_pattern(alias))

            patterns.append((skill, skill_patterns))
    return patterns


_PATTERNS = _build_patterns()

# Words that mark a line (and the lines under it) as "nice to have"
_NICE_PATTERN = re.compile(
    r"\b(nice[- ]to[- ]have|good[- ]to[- ]have|preferred|bonus|optional|plus)\b",
    re.IGNORECASE,
)


def _tidy(text):
    """Fix spacing quirks that PDFs often have, e.g. 'REST  APIs' or 'CI/ CD'."""
    text = re.sub(r"\s*/\s*", "/", text)   # 'CI/ CD' -> 'CI/CD'
    text = re.sub(r"\s+", " ", text)        # many spaces/newlines -> one space
    return text


def extract_skills(text):
    """Return a sorted list of official skill names found in the text."""
    text = _tidy(text)
    found = set()
    for skill, skill_patterns in _PATTERNS:
        if any(p.search(text) for p in skill_patterns):
            found.add(skill)
    return sorted(found)


def extract_jd_skills(jd_text):
    """Split a job description into (required skills, nice-to-have skills)."""
    required_lines = []
    nice_lines = []
    in_nice_section = False

    for line in jd_text.splitlines():
        if not line.strip():              # a blank line ends the nice-to-have part
            in_nice_section = False
            continue
        if _NICE_PATTERN.search(line):
            in_nice_section = True
        if in_nice_section:
            nice_lines.append(line)
        else:
            required_lines.append(line)

    required = extract_skills("\n".join(required_lines))
    nice = [s for s in extract_skills("\n".join(nice_lines)) if s not in required]
    return required, nice


def display_name(skill):
    """Nice-looking name for the screen, e.g. 'aws' -> 'AWS'."""
    return DISPLAY_NAMES.get(skill, skill.title())


def categorize_skills(skills):
    categorized = {}

    for category, category_skills in SKILL_CATEGORIES.items():
        matched = [skill for skill in skills if skill in category_skills]

        if matched:
            categorized[category] = sorted(matched)

    return categorized


def compare_skills(jd_skills, resume_skills):
    matched = sorted(set(jd_skills) & set(resume_skills))
    missing = sorted(set(jd_skills) - set(resume_skills))

    return matched, missing