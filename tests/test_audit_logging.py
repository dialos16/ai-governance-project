import json
from app.assistant import process_support_request
from app.audit_logger import log_audit_event


def test_audit_events_recorded_without_secrets(tmp_path):
    log_file = tmp_path / "audit.log"

    process_support_request("Email me at test@example.com or +77001234567", log_path=str(log_file))
    process_support_request("Should this customer receive a loan?", log_path=str(log_file))
    log_audit_event(
        "GOVERNANCE_CONTROL_TRIGGERED",
        {"control": "rate_limit", "api_key": "sk-secret-do-not-save", "password": "123"},
        log_path=str(log_file),
    )

    lines = log_file.read_text(encoding="utf-8").strip().splitlines()
    events = [json.loads(line) for line in lines]
    event_types = [e["event_type"] for e in events]

    assert "USER_REQUEST_RECEIVED" in event_types
    assert "PII_DETECTED_AND_MASKED" in event_types
    assert "HUMAN_REVIEW_REQUESTED" in event_types
    assert "AI_RESPONSE_GENERATED" in event_types
    assert "GOVERNANCE_CONTROL_TRIGGERED" in event_types

    for e in events:
        assert "timestamp" in e
        serialized = json.dumps(e)
        assert "sk-secret-do-not-save" not in serialized
        assert "password" not in e["details"]