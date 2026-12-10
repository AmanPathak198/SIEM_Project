
import json

from sqlalchemy.orm import Session

from app.database.models import Log, LogSource


def get_or_create_source(db: Session, source_os: str):

    source = db.query(LogSource).filter_by(
        source_name=f"{source_os}-lab"
    ).first()

    if source:
        return source

    source = LogSource(
        source_name=f"{source_os}-lab",
        operating_system=source_os,
        source_type="file_import"
    )

    db.add(source)
    db.flush()

    return source


def save_event(db: Session, event: dict):

    existing = db.query(Log).filter_by(
        event_hash=event["event_hash"]
    ).first()

    if existing:
        return False

    source = get_or_create_source(
        db,
        event["source_os"]
    )

    log = Log(
        source_id=source.id,
        event_id=event.get("event_id"),
        timestamp=event["timestamp"],
        source_os=event["source_os"],
        event_type=event["event_type"],
        username=event.get("username"),
        source_ip=event.get("source_ip"),
        severity=event["severity"],
        message=event["message"],
        raw_data=json.dumps(event["raw_data"]),
        event_hash=event["event_hash"]
    )

    db.add(log)

    return True
