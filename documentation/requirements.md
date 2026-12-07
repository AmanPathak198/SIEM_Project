
# Log Analysis and Threat Detection Using SIEM

# 1. Project Objective

Develop a lightweight Security Information and Event
Management (SIEM) application using Python.

The application will collect logs from Windows and
Linux systems, normalize log formats, identify
suspicious activities, correlate security events,
calculate risk scores, and visualize security
information through an interactive dashboard.

# 2. Functional Requirements

## FR01 - Windows Log Collection
The system shall collect Windows security events,
including authentication and account management events.

## FR02 - Linux Log Collection
The system shall collect Linux authentication and
system logs.

## FR03 - Log Normalization
The system shall convert different operating system
log formats into a common structure.

## FR04 - Database Integration
The system shall store normalized logs and security
information in SQLite.

## FR05 - Threat Detection
The system shall identify suspicious activities
using configurable rule-based detection.

## FR06 - Brute-force Detection
The system shall identify repeated failed login
attempts within a configurable time window.

## FR07 - Unauthorized User Creation Detection
The system shall identify user account creation
events and flag unexpected account creation.

## FR08 - Privilege Escalation Detection
The system shall identify suspicious privileged
activity and account/group membership changes.

## FR09 - File Modification Detection
The system shall monitor designated files and
identify unexpected modifications.

## FR10 - Event Correlation
The system shall correlate related security events
using timestamps, usernames, source IP addresses,
and event types where available.

## FR11 - Risk Scoring
The system shall calculate risk scores based on
event severity and correlated security activities.

## FR12 - Security Dashboard
The system shall provide an interactive dashboard
displaying logs, alerts, incidents, and analytics.

## FR13 - Report Generation
The system shall generate downloadable security
reports.

## FR14 - Offline Demonstration
The system shall support importing prepared Windows
and Linux log datasets without requiring live
operating system collection.

# 3. Non-Functional Requirements

## NFR01 - Performance
The application should process demonstration-scale
log datasets efficiently.

## NFR02 - Usability
The dashboard should be simple and understandable.

## NFR03 - Reliability
The system should handle malformed log entries
without terminating unexpectedly.

## NFR04 - Maintainability
The application should use a modular architecture.

## NFR05 - Portability
The application should be installable on another
Windows computer using documented setup instructions.

## NFR06 - Data Integrity
The system should preserve collected log information
and avoid unintended duplicate processing.

## NFR07 - Security
Sensitive configuration and system information
should not be exposed in application logs or
public source control.
