
from app.normalizers.windows_normalizer import (
    normalize_windows_event
)

from app.normalizers.linux_normalizer import (
    normalize_linux_event
)


def normalize_event(event):

    source = event["source"].lower()

    if source == "windows":
        return normalize_windows_event(event)

    elif source == "linux":
        return normalize_linux_event(event)

    raise ValueError(f"Unsupported source: {source}")