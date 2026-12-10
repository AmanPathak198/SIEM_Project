
from app.database.db import SessionLocal
from app.database.models import Incident


VALID_STATUSES = [
    "Open",
    "Investigating",
    "Resolved"
]


def update_incident_status(
    incident_id: int,
    new_status: str
):

    if new_status not in VALID_STATUSES:
        raise ValueError("Invalid incident status")

    db = SessionLocal()

    try:
        incident = db.query(Incident).filter_by(
            id=incident_id
        ).first()

        if not incident:
            return False

        incident.status = new_status

        db.commit()

        return True

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


def get_incident(incident_id: int):

    db = SessionLocal()

    try:
        return db.query(Incident).filter_by(
            id=incident_id
        ).first()

    finally:
        db.close()


def list_incidents():

    db = SessionLocal()

    try:
        return db.query(Incident).order_by(
            Incident.created_at.desc()
        ).all()

    finally:
        db.close()