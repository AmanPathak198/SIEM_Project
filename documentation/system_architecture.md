
# System Architecture

## Architecture Type
Modular Monolithic Architecture

## Layers

### 1. Log Sources
- Windows Security Event Logs
- Ubuntu Authentication Logs
- Imported Sample Log Files

### 2. Collection Layer
- Windows Collector
- Linux Collector
- File Import Collector

### 3. Processing Layer
- Raw Log Processing
- Log Normalization
- Validation
- Deduplication

### 4. Database Layer
- SQLite
- SQLAlchemy

### 5. Security Analysis Layer
- Threat Detection
- Event Correlation
- Risk Scoring

### 6. Presentation Layer
- Streamlit Dashboard
- Alert Management
- Incident Management
- Report Generation

## Processing Workflow

Log Sources -> Collection -> Normalization ->
Validation -> Database -> Detection ->
Correlation -> Risk Scoring -> Dashboard
