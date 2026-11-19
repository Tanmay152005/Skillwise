import pytest

from src.resume_validator import is_resume

GOOD = (
    "John Doe john@example.com +91 98765 43210 Skills Python Django Docker "
    "Experience Built REST APIs at Acme Education B.Tech Projects CI/CD pipeline"
)
INVOICE = (
    "Invoice #123 for services rendered this month. Education and experience are "
    "not included in this billing statement. Contact billing@example.com for questions."
)
PADDING = "some more words to reach the minimum length of the checker " * 2


def test_good_resume_is_accepted():
    assert is_resume(GOOD)


def test_invoice_is_rejected():
    assert not is_resume(INVOICE)


def test_too_short_is_rejected():
    assert not is_resume("skills education experience a@b.co")


def test_missing_contact_details_is_rejected():
    assert not is_resume("skills education experience projects " + PADDING)


def test_experienced_is_not_a_section_word():
    assert not is_resume("experienced skilled educated a@b.co " + PADDING)


@pytest.mark.parametrize("phone", [
    "+91 98765 43210", "98765-43210", "9876543210", "(987) 654-3210",
])
def test_phone_formats_are_accepted(phone):
    text = "skills education experience projects " + PADDING + " " + phone
    assert is_resume(text)