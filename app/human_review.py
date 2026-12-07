REVIEW_KEYWORDS = [
    "loan",
    "credit decision",
    "approve loan",
    "chargeback",
    "close account",
    "legal action",
    "complaint escalation",
]


def requires_human_review(message: str) -> bool:
    if not isinstance(message, str) or not message.strip():
        return False
    lowered = message.lower()
    return any(keyword in lowered for keyword in REVIEW_KEYWORDS)


def build_human_review_response(message: str) -> dict:
    return {
        "status": "PENDING REVIEW",
        "requires_human_review": True,
        "response": "This request requires human review.",
    }