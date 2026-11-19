import io
from pathlib import Path

import pytest
from pypdf import PdfWriter

from src.parser import extract_text_from_pdf

FIXTURE = Path(__file__).parent / "fixtures" / "good_resume.pdf"


def test_reads_text_from_a_real_pdf():
    with open(FIXTURE, "rb") as f:
        text = extract_text_from_pdf(f)
    assert "Django" in text
    assert "Jenkins" in text


def test_pdf_without_text_is_reported_as_scanned():
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    buffer = io.BytesIO()
    writer.write(buffer)
    buffer.seek(0)

    with pytest.raises(ValueError, match="scanned"):
        extract_text_from_pdf(buffer)


def test_file_that_is_not_a_pdf():
    with pytest.raises(ValueError, match="could not be read"):
        extract_text_from_pdf(io.BytesIO(b"this is not a pdf"))