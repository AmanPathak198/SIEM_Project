from pathlib import Path

from app.collectors.file_importer import import_logs


PROJECT_ROOT = Path(__file__).resolve().parents[2]
SAMPLE_DIR = PROJECT_ROOT / "sample_logs"


def test_windows_collector():
    file_path = SAMPLE_DIR / "windows" / "windows_sample.xml"

    events = import_logs(str(file_path), "windows")

    assert len(events) == 2
    assert events[0]["source"] == "windows"
    assert "EventID" in events[0]["raw_data"]


def test_linux_collector():
    file_path = SAMPLE_DIR / "linux" / "linux_sample.json"

    events = import_logs(str(file_path), "linux")

    assert len(events) == 2
    assert events[0]["source"] == "linux"
    assert "MESSAGE" in events[0]["raw_data"]


def test_invalid_source():
    try:
        import_logs("sample.txt", "unknown")
        assert False, "Expected ValueError"
    except ValueError:
        assert True