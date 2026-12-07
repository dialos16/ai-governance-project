import re

EMAIL_PATTERN = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
PHONE_PATTERN = re.compile(r"(?<!\w)(?:\+?\d[\d\s\-().]{6,}\d)(?!\w)")


def mask_pii(text: str) -> tuple[str, list[str]]:
    """
    Detect and mask PII (emails, phone numbers) in user text.
    Returns (masked_text, detected_types).
    """
    if not isinstance(text, str) or not text:
        return text, []

    detected: list[str] = []
    masked = text

    if EMAIL_PATTERN.search(masked):
        detected.append("EMAIL")
        masked = EMAIL_PATTERN.sub("[EMAIL]", masked)

    if PHONE_PATTERN.search(masked):
        detected.append("PHONE")
        masked = PHONE_PATTERN.sub("[PHONE]", masked)

    return masked, detected