
from app.database.db import SessionLocal
from app.database.models import DetectionRule


INITIAL_RULES = [
    {
        "rule_code": "BR-001",
        "rule_name": "Brute Force Login Detection",
        "description": "Repeated failed logins from the same IP and user.",
        "rule_type": "BRUTE_FORCE",
        "threshold": 5,
        "time_window": 300,
        "severity": "High"
    },
    {
        "rule_code": "AUTH-002",
        "rule_name": "Successful Login After Failed Attempts",
        "description": "Successful authentication following repeated failures.",
        "rule_type": "AUTH_SEQUENCE",
        "threshold": 5,
        "time_window": 600,
        "severity": "High"
    },
    {
        "rule_code": "USER-003",
        "rule_name": "New User Account Detection",
        "description": "A new local or system account was created.",
        "rule_type": "USER_CREATED",
        "threshold": 1,
        "time_window": 0,
        "severity": "Medium"
    },
    {
        "rule_code": "PRIV-004",
        "rule_name": "Privilege Activity Detection",
        "description": "Privileged activity was recorded.",
        "rule_type": "PRIVILEGE_ACTIVITY",
        "threshold": 1,
        "time_window": 0,
        "severity": "High"
    },
    {
        "rule_code": "FILE-005",
        "rule_name": "File Modification Detection",
        "description": "A monitored file was modified.",
        "rule_type": "FILE_MODIFIED",
        "threshold": 1,
        "time_window": 0,
        "severity": "Medium"
    }
]


def seed_detection_rules():

    db = SessionLocal()

    try:
        for item in INITIAL_RULES:

            existing = db.query(DetectionRule).filter_by(
                rule_code=item["rule_code"]
            ).first()

            if not existing:
                db.add(DetectionRule(**item))

        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()


if __name__ == "__main__":
    seed_detection_rules()
    print("Detection rules inserted successfully.")