
# Data Flow Design

## Level 0
Windows, Linux, and imported log files
provide information to the SIEM application.

The SIEM processes security information and
provides alerts, incidents, and reports to
the security analyst.

## Level 1

1. Collect logs from available sources.
2. Process raw log information.
3. Normalize records.
4. Validate and deduplicate records.
5. Store normalized logs in SQLite.
6. Apply detection rules.
7. Generate security alerts.
8. Correlate related activities.
9. Calculate risk scores.
10. Display results through the dashboard.
11. Generate security reports.
