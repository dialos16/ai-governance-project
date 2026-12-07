from app.audit_logger import log_audit_event
from app.human_review import build_human_review_response, requires_human_review
from app.privacy import mask_pii


def _generate_support_reply(sanitized_message: str) -> str:
    lowered = sanitized_message.lower()
    if "billing" in lowered or "invoice" in lowered:
        return "You can view and download your recent invoices in the billing section of your account."
    if "password" in lowered or "login" in lowered:
        return "Use the password reset option on the sign-in page to regain access to your account."
    return "Thank you for contacting customer support. How can I assist you today?"


def process_support_request(user_message: str, log_path: str | None = None) -> dict:
    kwargs = {"log_path": log_path} if log_path else {}

    log_audit_event("USER_REQUEST_RECEIVED", {"message_length": len(user_message)}, **kwargs)

    masked_message, detected_pii = mask_pii(user_message)
    if detected_pii:
        log_audit_event(
            "PII_DETECTED_AND_MASKED",
            {"masked_types": detected_pii, "governance_control": "pii_protection"},
            **kwargs,
        )

    if requires_human_review(masked_message):
        log_audit_event(
            "HUMAN_REVIEW_REQUESTED",
            {"status": "PENDING REVIEW", "governance_control": "human_oversight"},
            **kwargs,
        )
        return build_human_review_response(masked_message)

    reply = _generate_support_reply(masked_message)
    log_audit_event("AI_RESPONSE_GENERATED", {"status": "COMPLETED"}, **kwargs)
    return {
        "status": "COMPLETED",
        "requires_human_review": False,
        "masked_message": masked_message,
        "response": reply,
    }