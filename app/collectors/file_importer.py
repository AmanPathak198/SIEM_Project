from app.collectors.windows_collector import (
    collect_windows_logs
)

from app.collectors.linux_collector import (
    collect_linux_logs
)


def import_logs(file_path: str, source_type: str):
    """
    Route the file to the appropriate collector.
    """

    source_type = source_type.lower()

    if source_type == "windows":
        return collect_windows_logs(file_path)

    elif source_type == "linux":
        return collect_linux_logs(file_path)

    else:
        raise ValueError(
            f"Unsupported source type: {source_type}"
        )
