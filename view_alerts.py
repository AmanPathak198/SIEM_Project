
from app.database.db import SessionLocal
from app.database.models import Alert


db = SessionLocal()

try:
    alerts = db.query(Alert).order_by(
        Alert.created_at.desc()
    ).all()

    print(f"Total alerts: {len(alerts)}")

    for alert in alerts:

        print("\n-----------------------")
        print("Alert ID:", alert.id)
        print("Type:", alert.alert_type)
        print("Severity:", alert.severity)
        print("Username:", alert.username)
        print("Source IP:", alert.source_ip)
        print("Risk Score:", alert.risk_score)
        print("Status:", alert.status)
        print("Description:", alert.description)

finally:
    db.close()