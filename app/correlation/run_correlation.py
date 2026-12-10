from app.correlation.engine import correlate_alerts


if __name__ == "__main__":

    count = correlate_alerts()

    print(
        f"{count} new incidents created."
    )