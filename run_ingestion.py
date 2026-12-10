
from pathlib import Path

from app.pipeline import process_file


ROOT = Path(__file__).resolve().parent

windows_file = (
    ROOT / "sample_logs" /
    "windows" / "windows_sample.xml"
)

linux_file = (
    ROOT / "sample_logs" /
    "linux" / "linux_sample.json"
)


if __name__ == "__main__":

    print("\nImporting Windows logs...")

    windows_result = process_file(
        str(windows_file),
        "windows"
    )

    print(windows_result)

    print("\nImporting Linux logs...")

    linux_result = process_file(
        str(linux_file),
        "linux"
    )

    print(linux_result)