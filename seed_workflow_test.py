
import hashlib
import json
from datetime import datetime, timedelta, timezone

from app.database.db import SessionLocal
from app.database.models import Log, LogSource


USERNAME = "siem_test_user"
SOURCE_IP = "203.0.113.25"  # Reserved documentation IP


def seed_test_events():

    db = SessionLocal()

    try:
        # Find or create our test log source.
        source = db.query(LogSource).filter_by(
            source_name="workflow-test-lab"
        ).first()

        if not source:
            source = LogSource(
                source_name="workflow-test-lab",
                operating_system="linux",
                source_type="test"
            )

            db.add(source)
            db.flush()

        # Use today's UTC date, starting at 10:00 UTC.
        base_time = datetime.now(timezone.utc).replace(
            hour=10,
            minute=0,
            second=0,
            microsecond=0
        )

        test_events = [
            ("LOGIN_FAILED", 0, "Failed login attempt 1"),
            ("LOGIN_FAILED", 1, "Failed login attempt 2"),
            ("LOGIN_FAILED", 2, "Failed login attempt 3"),
            ("LOGIN_FAILED", 3, "Failed login attempt 4"),
            ("LOGIN_FAILED", 4, "Failed login attempt 5"),
            ("LOGIN_SUCCESS", 5, "Successful login"),
            ("PRIVILEGE_ACTIVITY", 8, "Privilege activity detected"),
        ]

        inserted = 0

        for event_type, minutes, message in test_events:

            event_time = base_time + timedelta(minutes=minutes)
            timestamp = event_time.isoformat()

            raw_data = {
                "test_event": True,
                "username": USERNAME,
                "source_ip": SOURCE_IP,
                "message": message
            }

            unique_data = {
                "source_os": "linux",
                "event_id": None,
                "timestamp": timestamp,
                "event_type": event_type,
                "username": USERNAME,
                "source_ip": SOURCE_IP,
                "message": message
            }

            event_hash = hashlib.sha256(
                json.dumps(
                    unique_data,
                    sort_keys=True
                ).encode("utf-8")
            ).hexdigest()

            # Avoid inserting the same test event twice.
            existing = db.query(Log).filter_by(
                event_hash=event_hash
            ).first()

            if existing:
                continue

            log = Log(
                source_id=source.id,
                event_id=None,
                timestamp=timestamp,
                source_os="linux",
                event_type=event_type,
                username=USERNAME,
                source_ip=SOURCE_IP,
                severity=(
                    "Medium"
                    if event_type == "LOGIN_FAILED"
                    else "High"
                    if event_type == "PRIVILEGE_ACTIVITY"
                    else "Informational"
                ),
                message=message,
                raw_data=json.dumps(raw_data),
                event_hash=event_hash
            )

            db.add(log)
            inserted += 1

        db.commit()

        print(f"Inserted {inserted} new test events.")
        print(f"Username: {USERNAME}")
        print(f"Source IP: {SOURCE_IP}")
        print("Test data is ready.")

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_test_events()
