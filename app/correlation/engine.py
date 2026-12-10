
from datetime import timedelta

from app.database.db import SessionLocal
from app.database.models import Alert, Incident, IncidentEvent

from app.detection.brute_force import parse_timestamp


CORRELATION_WINDOW = 15


def correlate_alerts():

    db = SessionLocal()

    try:
        alerts = db.query(Alert).filter(
            Alert.incident_id.is_(None),
            Alert.username.isnot(None),
            Alert.source_ip.isnot(None),
            Alert.event_timestamp.isnot(None)
        ).order_by(Alert.event_timestamp).all()

        created_incidents = 0

        processed = set()

        for alert in alerts:

            if alert.id in processed:
                continue

            alert_time = parse_timestamp(
                alert.event_timestamp
            )

            if not alert_time:
                continue

            end_time = alert_time + timedelta(
                minutes=CORRELATION_WINDOW
            )

            related = []

            for candidate in alerts:

                if candidate.id in processed:
                    continue

                if candidate.id == alert.id:
                    related.append(candidate)
                    continue

                candidate_time = parse_timestamp(
                    candidate.event_timestamp
                )

                if not candidate_time:
                    continue

                same_user = (
                    candidate.username == alert.username
                )

                same_ip = (
                    candidate.source_ip == alert.source_ip
                )

                within_window = (
                    alert_time <= candidate_time <= end_time
                )

                if same_user and same_ip and within_window:
                    related.append(candidate)

            if len(related) < 2:
                continue

            event_times = [
                parse_timestamp(item.event_timestamp)
                for item in related
            ]

            event_times = [
                item for item in event_times if item
            ]

            highest_score = max(
                item.risk_score or 0 for item in related
            )

            severity = (
                "Critical" if highest_score >= 90
                else "High" if highest_score >= 70
                else "Medium" if highest_score >= 40
                else "Low"
            )

            incident = Incident(
                incident_name=(
                    f"Correlated security activity - "
                    f"{alert.username}"
                ),
                description=(
                    f"{len(related)} related alerts detected "
                    f"for {alert.username} from {alert.source_ip}."
                ),
                severity=severity,
                risk_score=highest_score,
                status="Open",
                first_seen=min(event_times).isoformat(),
                last_seen=max(event_times).isoformat()
            )

            db.add(incident)
            db.flush()

            for item in related:

                item.incident_id = incident.id
                processed.add(item.id)

                if item.log_id:
                    db.add(IncidentEvent(
                        incident_id=incident.id,
                        log_id=item.log_id
                    ))

            created_incidents += 1

        db.commit()

        return created_incidents

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()