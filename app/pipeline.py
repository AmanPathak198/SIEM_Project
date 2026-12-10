
from app.collectors.file_importer import import_logs

from app.normalizers.normalizer import normalize_event
from app.normalizers.validator import validate_event
from app.normalizers.hashing import generate_event_hash

from app.database.db import SessionLocal
from app.database.repository import save_event


def process_file(file_path: str, source_type: str):

    raw_events = import_logs(file_path, source_type)

    result = {
        "total": len(raw_events),
        "saved": 0,
        "duplicates": 0,
        "invalid": 0,
        "errors": []
    }

    db = SessionLocal()

    try:
        for raw_event in raw_events:

            try:
                normalized = normalize_event(raw_event)

                validation = validate_event(normalized)

                if not validation["is_valid"]:
                    result["invalid"] += 1
                    result["errors"].extend(validation["errors"])
                    continue

                normalized["event_hash"] = (
                    generate_event_hash(normalized)
                )

                saved = save_event(db, normalized)

                if saved:
                    result["saved"] += 1
                else:
                    result["duplicates"] += 1

            except Exception as exc:
                result["errors"].append(str(exc))

        db.commit()

    except Exception:
        db.rollback()
        raise

    finally:
        db.close()

    return result