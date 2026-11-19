import re

RESUME_SECTIONS = [
    "skills",
    "education",
    "experience",
    "projects",
    "internship",
    "certifications",
    "summary",
    "objective",
]

MIN_SECTIONS = 3   # a real resume has at least 3 of the words above
MIN_WORDS = 20     # blocks nearly empty documents


def _count_sections(text):
    # \b means "whole word only", so "experienced" does not count as "experience"
    return sum(
        1 for section in RESUME_SECTIONS
        if re.search(r"\b" + section + r"\b", text)
    )


def _has_email(text):
    return re.search(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", text) is not None


def _has_phone(text):
    # Find stretches made of digits, spaces, dashes, dots and brackets,
    # then accept them if they contain 10 to 13 digits.
    for match in re.finditer(r"\+?\d[\d\s().-]{8,}\d", text):
        digits = re.sub(r"\D", "", match.group())
        if 10 <= len(digits) <= 13:
            return True
    return False


def is_resume(text):
    text = text.lower()

    if len(text.split()) < MIN_WORDS:
        return False

    if _count_sections(text) < MIN_SECTIONS:
        return False

    return _has_email(text) or _has_phone(text)