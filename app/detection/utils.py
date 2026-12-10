
import hashlib

from app.database.models import Alert


def create_alert(
    db,
    rule,
    event,
    alert_type,
    description,
    fingerprint_key,
    risk_score
):

    fingerprint = hashlib.sha256(
        fingerprint_key.encode("utf-8")
    ).hexdigest()

    existing = db.query(Alert).filter_by(
        fingerprint=fingerprint
    ).first()

    if existing:
        return False

    db.add(Alert(
        rule_id=rule.id,
        log_id=event.id,
        alert_type=alert_type,
        description=description,
        severity=rule.severity,
        risk_score=risk_score,
        username=event.username,
        source_ip=event.source_ip,
        event_timestamp=event.timestamp,
        fingerprint=fingerprint
    ))

    return True