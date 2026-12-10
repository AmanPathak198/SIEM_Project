
from app.database.db import SessionLocal
from app.database.models import Log, Alert, DetectionRule

from app.detection.utils import create_alert


def detect_user_creation():

    db = SessionLocal()

    try:
        rule = db.query(DetectionRule).filter_by(
            rule_code="USER-003",
            is_enabled=True
        ).first()

        if not rule:
            return 0

        events = db.query(Log).filter_by(
            event_type="USER_CREATED"
        ).all()

        count = 0

        for event in events:

            if create_alert(
                db=db,
                rule=rule,
                event=event,
                alert_type="USER_CREATED",
                description=(
                    f"New user account activity detected: "
                    f"{event.username or 'Unknown user'}"
                ),
                fingerprint_key=f"{rule.rule_code}:{event.id}",
                risk_score=40
            ):
                count += 1

        db.commit()
        return count

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def detect_privilege_activity():

    db = SessionLocal()

    try:
        rule = db.query(DetectionRule).filter_by(
            rule_code="PRIV-004",
            is_enabled=True
        ).first()

        if not rule:
            return 0

        events = db.query(Log).filter_by(
            event_type="PRIVILEGE_ACTIVITY"
        ).all()

        count = 0

        for event in events:

            if create_alert(
                db=db,
                rule=rule,
                event=event,
                alert_type="PRIVILEGE_ACTIVITY",
                description=(
                    "Privileged activity detected: "
                    f"{event.message}"
                ),
                fingerprint_key=f"{rule.rule_code}:{event.id}",
                risk_score=70
            ):
                count += 1

        db.commit()
        return count

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()