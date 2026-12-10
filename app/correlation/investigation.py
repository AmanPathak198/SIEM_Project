
from app.database.db import SessionLocal

from app.database.models import (
    Incident,
    IncidentEvent,
    Log,
    Alert
)


def get_incident_details(incident_id: int):

    db = SessionLocal()

    try:
        incident = db.query(Incident).filter_by(
            id=incident_id
        ).first()

        if not incident:
            return None

        alerts = db.query(Alert).filter_by(
            incident_id=incident_id
        ).all()

        event_links = db.query(IncidentEvent).filter_by(
            incident_id=incident_id
        ).all()

        logs = []

        for link in event_links:

            log = db.query(Log).filter_by(
                id=link.log_id
            ).first()

            if log:
                logs.append(log)

        return {
            "incident": incident,
            "alerts": alerts,
            "logs": logs
        }

    finally:
        db.close()