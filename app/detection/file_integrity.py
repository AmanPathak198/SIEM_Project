
import hashlib


def calculate_file_hash(file_path):

    sha256 = hashlib.sha256()

    with open(file_path, "rb") as file:

        for chunk in iter(
            lambda: file.read(4096),
            b""
        ):
            sha256.update(chunk)

    return sha256.hexdigest()


def check_file_integrity(file_path, baseline_hash):

    current_hash = calculate_file_hash(file_path)

    return {
        "file_path": file_path,
        "baseline_hash": baseline_hash,
        "current_hash": current_hash,
        "is_modified": current_hash != baseline_hash
    }