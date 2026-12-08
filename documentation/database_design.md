
# Database Design

Database: SQLite
ORM: SQLAlchemy

## Tables

1. log_sources
2. logs
3. detection_rules
4. alerts
5. incidents
6. incident_events
7. monitored_files

## Relationships

- One log source can generate multiple logs.
- One log source can have multiple monitored files.
- One detection rule can generate multiple alerts.
- One log can trigger multiple alerts.
- One incident can contain multiple event associations.
- One log can be associated with multiple incidents.

## Important Constraints

- Primary keys for all tables.
- Foreign keys for relationships.
- Unique event hashes for log deduplication.
- Indexes on frequently queried columns.
- UTC timestamps.
- Nullable source IP and username fields.
- Original log data retained for investigation.
