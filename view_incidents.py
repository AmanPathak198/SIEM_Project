
from app.correlation.incident_manager import list_incidents
from app.correlation.investigation import get_incident_details


incidents = list_incidents()

print(f"Total incidents: {len(incidents)}")

for incident in incidents:

    print("\n================================")
    print("Incident ID:", incident.id)
    print("Name:", incident.incident_name)
    print("Severity:", incident.severity)
    print("Risk Score:", incident.risk_score)
    print("Status:", incident.status)
    print("First Seen:", incident.first_seen)
    print("Last Seen:", incident.last_seen)

    details = get_incident_details(incident.id)

    print("\nRelated Alerts:")

    for alert in details["alerts"]:
        print(
            alert.id,
            alert.alert_type,
            alert.description
        )

    print("\nRelated Logs:")

    for log in details["logs"]:
        print(
            log.id,
            log.event_type,
            log.username,
            log.source_ip
        )