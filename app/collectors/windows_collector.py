import xml.etree.ElementTree as ET
from pathlib import Path


def collect_windows_logs(file_path: str) -> list[dict]:
    """
    Read Windows XML event exports.
    Return individual events without changing their contents.
    """

    path = Path(file_path)

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    tree = ET.parse(path)
    root = tree.getroot()

    events = []

    for event in root.findall("Event"):
        events.append({
            "source": "windows",
            "raw_data": ET.tostring(
                event,
                encoding="unicode"
            )
        })

    return events