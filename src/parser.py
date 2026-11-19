from pypdf import PdfReader

MAX_PAGES = 10   # resumes are short, so only read the first pages


def extract_text_from_pdf(file) -> str:
    """
    Extract text from a PDF.
    `file` is the uploaded file object itself (no saving to disk needed).
    Raises ValueError with a message that is safe to show to the user.
    """
    try:
        reader = PdfReader(file)
    except Exception:
        raise ValueError(
            "This file could not be read as a PDF. Please upload a different file."
        ) from None

    # Password-protected PDFs
    if reader.is_encrypted:
        try:
            unlocked = reader.decrypt("")
        except Exception:
            unlocked = 0
        if not unlocked:
            raise ValueError(
                "This PDF is password-protected. Please upload an unlocked copy."
            )

    text = ""
    try:
        for page in reader.pages[:MAX_PAGES]:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "
    except Exception:
        raise ValueError(
            "This file could not be read as a PDF. Please upload a different file."
        ) from None

    text = text.strip()

    if not text:
        raise ValueError(
            "This PDF looks scanned (no selectable text). Please upload a text-based PDF."
        )

    return text