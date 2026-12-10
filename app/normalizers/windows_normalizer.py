import xml.etree.ElementTree as ET


def get_child_text(element, name):
    """
    Find a child by its local XML tag name.
    Handles XML namespaces.
    """
    for child in element.iter():
        local_name = child.tag.split("}")[-1]

        if local_name == name:
            return child.text

    return None


def normalize_windows_event(event):
    root = ET.fromstring(event["raw_data"])

    event_id = get_child_text(root, "EventID")
    timestamp = None
    computer = get_child_text(root, "Computer")

    for element in root.iter():
        if element.tag.split("}")[-1] == "TimeCreated":
            timestamp = element.attrib.get("SystemTime")

    event_data = {}

    for element in root.iter():
        if element.tag.split("}")[-1] == "Data":
            name = element.attrib.get("Name")

            if name:
                event_data[name] = element.text

    event_type = "UNKNOWN"
    severity = "Informational"

    if event_id == "4625":
        event_type = "LOGIN_FAILED"
        severity = "Medium"

    elif event_id == "4624":
        event_type = "LOGIN_SUCCESS"
        severity = "Informational"

    elif event_id == "4720":
        event_type = "USER_CREATED"
        severity = "Medium"

    elif event_id == "4672":
        event_type = "PRIVILEGE_ACTIVITY"
        severity = "High"

    return {
        "timestamp": timestamp,
        "source_os": "windows",
        "event_id": event_id,
        "event_type": event_type,
        "username": (
            event_data.get("TargetUserName")
            or event_data.get("SubjectUserName")
        ),
        "source_ip": event_data.get("IpAddress"),
        "severity": severity,
        "message": f"Windows event {event_id} on {computer}",
        "raw_data": event["raw_data"]
    }