
from datetime import datetime, timezone
from sqlalchemy import Boolean, Float
from sqlalchemy import UniqueConstraint


from sqlalchemy import (
    Column,
    Integer,
    String,
    Text,
    DateTime,
    ForeignKey
)

from app.database.db import Base


class LogSource(Base):

    __tablename__ = "log_sources"

    id = Column(Integer, primary_key=True, index=True)

    source_name = Column(String(100), nullable=False)
    operating_system = Column(String(50), nullable=False)
    source_type = Column(String(50), nullable=False)

    hostname = Column(String(100), nullable=True)
    ip_address = Column(String(50), nullable=True)

    is_active = Column(Integer, default=1)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )


class Log(Base):

    __tablename__ = "logs"

    id = Column(Integer, primary_key=True, index=True)

    source_id = Column(
        Integer,
        ForeignKey("log_sources.id"),
        nullable=False
    )

    event_id = Column(String(50), nullable=True)

    timestamp = Column(String(50), nullable=False)

    source_os = Column(String(50), nullable=False)
    event_type = Column(String(100), nullable=False)

    username = Column(String(100), nullable=True)
    source_ip = Column(String(50), nullable=True)

    severity = Column(String(30), nullable=False)
    message = Column(Text, nullable=False)

    raw_data = Column(Text, nullable=False)

    event_hash = Column(
        String(64),
        unique=True,
        nullable=False,
        index=True
    )

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )


class DetectionRule(Base):

    __tablename__ = "detection_rules"

    id = Column(Integer, primary_key=True, index=True)

    rule_code = Column(String(30), unique=True, nullable=False)
    rule_name = Column(String(150), nullable=False)
    description = Column(Text, nullable=True)

    rule_type = Column(String(50), nullable=False)

    threshold = Column(Integer, nullable=True)
    time_window = Column(Integer, nullable=True)

    severity = Column(String(30), nullable=False)
    is_enabled = Column(Boolean, default=True)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )


class Alert(Base):

    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)

    rule_id = Column(
        Integer,
        ForeignKey("detection_rules.id"),
        nullable=False
    )

    log_id = Column(
        Integer,
        ForeignKey("logs.id"),
        nullable=True
    )

    alert_type = Column(String(100), nullable=False)
    description = Column(Text, nullable=False)

    severity = Column(String(30), nullable=False)
    risk_score = Column(Integer, default=0)

    username = Column(String(100), nullable=True)
    source_ip = Column(String(50), nullable=True)

    event_timestamp = Column(String(50), nullable=True)
    incident_id = Column(Integer,ForeignKey("incidents.id"), nullable=True)

    # Prevent the same detection from creating repeated alerts.
    fingerprint = Column(
        String(64),
        unique=True,
        nullable=False
    )

    status = Column(String(30), default="Open")

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )

class Incident(Base):

    __tablename__ = "incidents"

    id = Column(Integer, primary_key=True, index=True)

    incident_name = Column(String(200), nullable=False)
    description = Column(Text, nullable=True)

    severity = Column(String(30), nullable=False)
    risk_score = Column(Integer, default=0)

    status = Column(String(30), default="Open")

    first_seen = Column(String(50), nullable=True)
    last_seen = Column(String(50), nullable=True)

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )


class IncidentEvent(Base):

    __tablename__ = "incident_events"

    id = Column(Integer, primary_key=True, index=True)

    incident_id = Column(
        Integer,
        ForeignKey("incidents.id"),
        nullable=False
    )

    log_id = Column(
        Integer,
        ForeignKey("logs.id"),
        nullable=False
    )

    created_at = Column(
        DateTime,
        default=lambda: datetime.now(timezone.utc)
    )