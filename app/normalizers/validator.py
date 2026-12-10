
REQUIRED_FIELDS = [
    "timestamp",
    "source_os",
    "event_type",
    "severity",
    "message",
    "raw_data"
]


def validate_event(event):

    errors = []

    for field in REQUIRED_FIELDS:
        if event.get(field) is None:
            errors.append(f"Missing required field: {field}")

    if event.get("source_os") not in ["windows", "linux"]:
        errors.append("Invalid source_os")

    allowed_types = [
        "LOGIN_SUCCESS",
        "LOGIN_FAILED",
        "USER_CREATED",
        "PRIVILEGE_ACTIVITY",
        "FILE_MODIFIED",
        "UNKNOWN"
    ]

    if event.get("event_type") not in allowed_types:
        errors.append("Invalid event_type")

    allowed_severities = [
        "Informational",
        "Low",
        "Medium",
        "High",
        "Critical"
    ]

    if event.get("severity") not in allowed_severities:
        errors.append("Invalid severity")

    return {
        "is_valid": len(errors) == 0,
        "errors": errors
    }