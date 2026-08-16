# Network Observability and Incident Response Platform

## The Problem

Reliability teams need more than raw logs. They need a dependable path from service metric ingestion to threshold detection, incident ownership, response status, and an audit trail that explains what happened.

## The Solution

Network Observability Incident Platform ingests service metrics, applies threshold rules, creates incidents for critical error rates, records audit events, and exposes a response dashboard. Its relational model separates metric evidence from incident state so teams can review the signal, acknowledge the incident, and preserve response history.

## Live Demo & Tech Stack

Run `./start-lan.sh` and open `http://SERVER_IP:8160`.

| Layer | Technologies |
|---|---|
| API | FastAPI and Pydantic |
| Persistence | SQLite WAL with metric, incident, transition, and audit records |
| Reliability | Threshold detection, incident status machine, evidence history |
| Interface | Responsive HTML5, CSS3, browser JavaScript |
| LAN | Shared dashboard for operations and on-call PCs |
| Verification | pytest and GitHub Actions |

## Local Setup & Run Instructions

```bash
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
pytest
chmod +x start-lan.sh
./start-lan.sh
```

Allow TCP port `8160` on the server firewall and connect operations PCs through its LAN IP. Add a durable time-series backend, authentication, alert integrations, TLS, and retention policy before commercial deployment.

## System Documentation (Mermaid.js)

### System Architecture Diagram

```mermaid
flowchart LR
  Agent[Metric agent] --> API[Observability API]
  API --> Rules[Threshold rule engine]
  Rules --> Incidents[Incident workflow]
  Incidents --> DB[(SQLite WAL database)]
  DB --> Dashboard[Response dashboard]
```

### Entity-Relationship Diagram (ERD)

```mermaid
erDiagram
  METRIC_EVENT ||--o{ INCIDENT : triggers
  INCIDENT ||--o{ INCIDENT_EVENT : changes
  METRIC_EVENT { int id string service string metric float value string host }
  INCIDENT { int id string service string severity string status string summary int metric_event_id }
  INCIDENT_EVENT { int id int incident_id string status string note datetime created_at }
```

### Data Flow Diagram

```mermaid
flowchart TB
  Agent[Service metric] --> Validate[Validate event]
  Validate --> Store[Store metric evidence]
  Store --> Evaluate[Evaluate threshold]
  Evaluate --> Incident[Create or update incident]
  Incident --> Response[Acknowledge and resolve]
  Response --> Audit[Preserve audit history]
```

### Use Case Diagram

```mermaid
flowchart LR
  Agent((Metric agent)) --> Ingest[Send metric]
  OnCall((On-call engineer)) --> Respond[Acknowledge incident]
  Manager((Reliability manager)) --> Review[Review incidents]
  Auditor((Auditor)) --> History[Inspect response history]
  Ingest --> Platform[Observability platform]
  Respond --> Platform
  Review --> Platform
  History --> Platform
```

### Sequence Diagram for the Core User Interaction Loop

```mermaid
sequenceDiagram
  participant A as Metric agent
  participant P as Platform API
  participant D as Database
  participant O as On-call dashboard
  A->>P: Send service metric
  P->>P: Validate metric
  P->>D: Store metric evidence
  P->>D: Evaluate threshold and create incident
  D-->>P: Commit incident and audit event
  P-->>A: Return ingestion result
  O->>P: Request open incidents
  P->>D: Read incidents and history
  D-->>P: Return response queue
  P-->>O: Render incident dashboard
```

## Owner

Created and maintained by Kholipha Ahmmad Al-Amin.

Software Engineer and AI Specialist.

Founder and CEO of EquiSaaS BD.

Principal Consultant at AR IT Consultancy.

Full Stack Developer and SaaS Product Builder.

### Official links

- Portfolio: https://kholipha-ahmmad-al-amin.equisaas-bd.com/
- GitHub: https://github.com/kholipha-ahmmad-al-amin
- LinkedIn: https://www.linkedin.com/in/kholipha-ahmmad-al-amin
- X: https://x.com/al_amin5519
- Facebook: https://www.facebook.com/kholipha.ahmmad.al.amin
- Instagram: https://www.instagram.com/kholipha-ahmmad-al-amin

## Ownership

This project was created and is maintained by Kholipha Ahmmad Al-Amin.
