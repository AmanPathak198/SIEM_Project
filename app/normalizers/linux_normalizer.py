
from datetime import datetime, timezone
import re


def normalize_linux_event(event):
    raw = event["raw_data"]

    message = raw.get("MESSAGE", "")
    username = None
    source_ip = None

    failed = re.search(
        r"Failed password for (?:invalid user )?(\S+) from ([\d.]+)",
        message
    )

    successful = re.search(
        r"Accepted \S+ for (\S+) from ([\d.]+)",
        message
    )

    if failed:
        event_type = "LOGIN_FAILED"
        severity = "Medium"
        username = failed.group(1)
        source_ip = failed.group(2)

    elif successful:
        event_type = "LOGIN_SUCCESS"
        severity = "Informational"
        username = successful.group(1)
        source_ip = successful.group(2)

    elif re.search(r"\bnew user\b|\buseradd\b", message, re.I):
        event_type = "USER_CREATED"
        severity = "Medium"

    elif re.search(r"\bsudo\b", message, re.I):
        event_type = "PRIVILEGE_ACTIVITY"
        severity = "High"

    else:
        event_type = "UNKNOWN"
        severity = "Informational"

    timestamp = None

    journal_timestamp = raw.get("__REALTIME_TIMESTAMP")

    if journal_timestamp:
        timestamp = datetime.fromtimestamp(
            int(journal_timestamp) / 1_000_000,
            tz=timezone.utc
        ).isoformat()

    return {
        "timestamp": timestamp,
        "source_os": "linux",
        "event_id": None,
        "event_type": event_type,
        "username": username,
        "source_ip": source_ip,
        "severity": severity,
        "message": message,
        "raw_data": raw
    }