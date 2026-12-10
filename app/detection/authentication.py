
import hashlib
import json

from datetime import timedelta

from app.detection.brute_force import parse_timestamp
from app.database.db import SessionLocal
from app.database.models import Log, Alert, DetectionRule


def detect_success_after_failures():

    db = SessionLocal()

    try:
        rule = db.query(DetectionRule).filter_by(
            rule_code="AUTH-002",
            is_enabled=True
        ).first()

        if not rule:
            return 0

        events = db.query(Log).filter(
            Log.event_type.in_([
                "LOGIN_FAILED",
                "LOGIN_SUCCESS"
            ])
        ).all()

        events = [
            event for event in events
            if event.username and event.source_ip
            and parse_timestamp(event.timestamp)
        ]

        events.sort(
            key=lambda event: parse_timestamp(event.timestamp)
        )

        groups = {}

        for event in events:
            key = (event.username, event.source_ip)
            groups.setdefault(key, []).append(event)

        created = 0

        for (username, source_ip), records in groups.items():

            for index, success in enumerate(records):

                if success.event_type != "LOGIN_SUCCESS":
                    continue

                success_time = parse_timestamp(
                    success.timestamp
                )

                start_time = success_time - timedelta(
                    seconds=rule.time_window
                )

                failures = [
                    event for event in records[:index]
                    if event.event_type == "LOGIN_FAILED"
                    and start_time <= parse_timestamp(
                        event.timestamp
                    ) < success_time
                ]

                if len(failures) < rule.threshold:
                    continue

                event_ids = sorted(
                    [event.id for event in failures]
                    + [success.id]
                )

                fingerprint = hashlib.sha256(
                    json.dumps({
                        "rule": rule.rule_code,
                        "event_ids": event_ids
                    }, sort_keys=True).encode()
                ).hexdigest()

                exists = db.query(Alert).filter_by(
                    fingerprint=fingerprint
                ).first()

                if exists:
                    continue

                db.add(Alert(
                    rule_id=rule.id,
                    log_id=success.id,
                    alert_type="SUCCESS_AFTER_FAILURES",
                    description=(
                        f"Successful login for {username} from "
                        f"{source_ip} after {len(failures)} "
                        "failed attempts."
                    ),
                    severity=rule.severity,
                    risk_score=70,
                    username=username,
                    source_ip=source_ip,
                    event_timestamp=success.timestamp,
                    fingerprint=fingerprint
                ))

                created += 1

        db.commit()
        return created

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()