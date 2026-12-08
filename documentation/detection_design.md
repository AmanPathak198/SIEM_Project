
# Detection and Correlation Design

## Detection Scenarios

### 1. Brute-force Activity
Condition:
Five or more failed login events from the
same IP and username within five minutes.

### 2. Unauthorized User Creation
Condition:
Identify account creation events and compare
them against expected or authorized activity.

### 3. Privilege Escalation
Condition:
Identify suspicious privileged activity and
unexpected group membership changes.

### 4. File Modification
Condition:
Identify changes to designated monitored
files through audit events or file integrity
monitoring.

## Event Correlation

Correlation attributes:
- Username
- Source IP
- Timestamp
- Event type
- Alert category

## Risk Scoring

Initial severity mapping:
- Low: 20
- Medium: 40
- High: 70
- Critical: 90

Scores will be calibrated during testing.

## Incident Management

Related alerts and events will be associated
with incidents for investigation.
