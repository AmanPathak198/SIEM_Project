
import hashlib
import json


def generate_event_hash(event):

    unique_data = {
        "source_os": event["source_os"],
        "event_id": event.get("event_id"),
        "timestamp": event["timestamp"],
        "event_type": event["event_type"],
        "username": event.get("username"),
        "source_ip": event.get("source_ip"),
        "message": event["message"]
    }

    serialized = json.dumps(
        unique_data,
        sort_keys=True
    )

    return hashlib.sha256(
        serialized.encode("utf-8")
    ).hexdigest()