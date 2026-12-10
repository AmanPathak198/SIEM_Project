
import hashlib
import json

from datetime import datetime, timedelta, timezone

from app.database.db import SessionLocal
from app.database.models import Log, Alert, DetectionRule


def parse_timestamp(value):

    if not value:
        return None

    value = value.replace("Z", "+00:00")

    dt = datetime.fromisoformat(value)

    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)

    return dt.astimezone(timezone.utc)


def create_fingerprint(data):

    raw = json.dumps(data, sort_keys=True)

    return hashlib.sha256(
        raw.encode("utf-8")
    ).hexdigest()


def detect_brute_force():

    db = SessionLocal()

    try:
        rule = db.query(DetectionRule).filter_by(
            rule_code="BR-001",
            is_enabled=True
        ).first()

        if not rule:
            return 0

        events = db.query(Log).filter_by(
            event_type="LOGIN_FAILED"
        ).all()

        groups = {}

        for event in events:

            if not event.username or not event.source_ip:
                continue

            timestamp = parse_timestamp(event.timestamp)

            if not timestamp:
                continue

            key = (event.username, event.source_ip)

            groups.setdefault(key, []).append(
                (timestamp, event)
            )

        created = 0

        for (username, source_ip), records in groups.items():

            records.sort(key=lambda item: item[0])

            for index in range(len(records)):

                start_time = records[index][0]
                end_time = start_time + timedelta(
                    seconds=rule.time_window
                )

                matching = [
                    item for item in records[index:]
                    if start_time <= item[0] <= end_time
                ]

                if len(matching) < rule.threshold:
                    continue

                event_ids = sorted(
                    item[1].id for item in matching
                )

                fingerprint = create_fingerprint({
                    "rule": rule.rule_code,
                    "username": username,
                    "source_ip": source_ip,
                    "event_ids": event_ids
                })

                exists = db.query(Alert).filter_by(
                    fingerprint=fingerprint
                ).first()

                if exists:
                    continue

                alert = Alert(
                    rule_id=rule.id,
                    log_id=matching[-1][1].id,
                    alert_type="BRUTE_FORCE",
                    description=(
                        f"{len(matching)} failed logins for "
                        f"{username} from {source_ip} "
                        f"within {rule.time_window} seconds."
                    ),
                    severity=rule.severity,
                    risk_score=70,
                    username=username,
                    source_ip=source_ip,
                    event_timestamp=start_time.isoformat(),
                    fingerprint=fingerprint
                )

                db.add(alert)
                created += 1

        db.commit()

        return created

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()