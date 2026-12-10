
from app.detection.brute_force import detect_brute_force
from app.detection.authentication import (
    detect_success_after_failures
)

from app.detection.user_activity import (
    detect_user_creation,
    detect_privilege_activity
)


def run_all_detections():

    results = {}

    results["brute_force"] = detect_brute_force()

    results["success_after_failures"] = (
        detect_success_after_failures()
    )

    results["user_creation"] = detect_user_creation()

    results["privilege_activity"] = (
        detect_privilege_activity()
    )

    return results


if __name__ == "__main__":

    output = run_all_detections()

    print("\nDetection Results")
    print("-----------------")

    for rule, count in output.items():
        print(f"{rule}: {count} new alerts")