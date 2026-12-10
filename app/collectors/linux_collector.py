import json
from pathlib import Path


def collect_linux_logs(file_path: str) -> list[dict]:
    """
    Read Linux journal JSON Lines.
    Return each original record.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    events = []

    with path.open("r", encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):

            if not line.strip():
                continue

            try:
                raw_event = json.loads(line)

                events.append({
                    "source": "linux",
                    "raw_data": raw_event
                })

            except json.JSONDecodeError as exc:
                raise ValueError(
                    f"Invalid JSON at line {line_number}"
                ) from exc

    return events