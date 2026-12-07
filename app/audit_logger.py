import json
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_LOG_PATH = Path("reports/audit.log")


def log_audit_event(
    event_type: str,
    details: dict | None = None,
    log_path: Path | str = DEFAULT_LOG_PATH,
) -> dict:
    path = Path(log_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    safe_details = {}
    if isinstance(details, dict):
        forbidden_keys = {"password", "api_key", "apikey", "token", "secret", "raw_message"}
        for k, v in details.items():
            if k.lower() not in forbidden_keys:
                safe_details[k] = v

    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": event_type,
        "details": safe_details,
    }

    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

    return record