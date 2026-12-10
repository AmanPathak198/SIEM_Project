
from app.database.db import SessionLocal
from app.database.models import Log


db = SessionLocal()

try:
    logs = db.query(Log).order_by(Log.id).all()

    print(f"Total stored logs: {len(logs)}")

    for log in logs:

        print("\n---------------------------")
        print("ID:", log.id)
        print("OS:", log.source_os)
        print("Event:", log.event_type)
        print("Username:", log.username)
        print("Source IP:", log.source_ip)
        print("Severity:", log.severity)
        print("Message:", log.message)

finally:
    db.close()