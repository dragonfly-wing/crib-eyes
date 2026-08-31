# Crib Eye

**Crib Eye** is a security telemetry analysis platform for ingesting heterogeneous security logs, normalizing them into a common schema, detecting anomalous activity, correlating related events, classifying threats, and generating investigation and mitigation workflows.

The project combines deterministic processing, statistical anomaly detection, threat-intelligence knowledge bases, and LLM-assisted analysis to turn raw security telemetry into structured security findings.

---

## What It Does

Crib Eye processes security data through a multi-stage analysis pipeline:

```text
Raw Security Logs
       │
       ▼
┌──────────────────┐
│ Log Ingestion     │
└────────┬─────────┘
         ▼
┌──────────────────┐
│ ECS Normalization │
└────────┬─────────┘
         ▼
┌──────────────────┐
│ Feature Extraction│
└────────┬─────────┘
         ▼
┌──────────────────┐
│ Anomaly Detection │
└────────┬─────────┘
         ▼
┌──────────────────┐
│ Event Correlation │
└────────┬─────────┘
         ▼
┌──────────────────┐
│ Threat Classifier │
└────────┬─────────┘
         ▼
┌──────────────────┐
│ MITRE ATT&CK      │
│ Mapping            │
└────────┬─────────┘
         ▼
┌──────────────────┐
│ Entity / Graph    │
│ Analysis          │
└────────┬─────────┘
         ▼
┌──────────────────┐
│ Playbook          │
│ Generation        │
└──────────────────┘
```

The resulting analysis is exposed through a FastAPI backend and presented through a React-based frontend.

---

## Key Capabilities

### Log Ingestion & Normalization

Crib Eye accepts security telemetry from different sources and processes it into a common representation based around the Elastic Common Schema (ECS).

This allows downstream components to work with heterogeneous logs without requiring every analysis component to understand every vendor-specific format.

The repository includes structured and unstructured security datasets covering sources such as:

* Cloud and cloud-security telemetry
* Identity and SaaS activity
* Endpoint and Sysmon-style events
* Network telemetry
* Web-server logs
* Security alerts
* AI and AI-agent telemetry

---

### Feature Extraction

The feature extraction stage converts normalized events into numerical and statistical features that can be used for behavioral analysis.

Examples include event counts, unique actions, unique source IPs, write ratios, and other aggregated properties used to characterize activity clusters.

---

### Anomaly Detection

The system identifies potentially anomalous clusters of activity using extracted behavioral features.

Anomaly scores and related cluster-level signals are passed to subsequent correlation and threat-classification stages rather than treating individual events in isolation.

---

### Event Correlation

Related security events are grouped into activity clusters using entities and temporal relationships.

Clusters can contain entities such as:

```text
user.name::john.doe
source.ip::198.51.100.42
```

along with temporal and behavioral scores describing the relationship between events.

---

### Threat Classification

Crib Eye maps suspicious activity to MITRE ATT&CK techniques.

The classifier uses the underlying ECS events as its primary classification signal, combining keyword-based matching against ATT&CK technique descriptions with contextual priors such as data-source compatibility, tactic sequence, and cluster context. When the local scoring signal is insufficient, the system can fall back to a local LLM.

---

### MITRE ATT&CK & D3FEND

The repository includes MITRE ATT&CK knowledge data and D3FEND mappings.

These knowledge bases allow detected activity to be associated with offensive techniques and corresponding defensive measures.

The project therefore supports moving from:

```text
Observed Activity
       ↓
ATT&CK Technique
       ↓
Defensive Technique
       ↓
Recommended Mitigation
```

---

### Entity & Graph Analysis

Crib Eye extracts entities from security events and provides graph-based visualization of relationships between them.

This helps analysts investigate relationships between users, IP addresses, hosts, processes, and other entities involved in suspicious activity.

A graph visualization endpoint is available through the backend API.

---

### Playbook Generation

The platform can generate tactical response playbooks for detected anomaly clusters.

Playbooks can be generated:

* For an individual cluster
* For a selected group of related clusters
* For all active clusters

The batch generation endpoint streams progress using Server-Sent Events (SSE).

---

## Architecture

The repository is organized into three primary layers:

```text
                 ┌─────────────────────┐
                 │      Frontend       │
                 │   React + TypeScript│
                 └──────────┬──────────┘
                            │
                         REST API
                            │
                 ┌──────────▼──────────┐
                 │       Backend       │
                 │      FastAPI        │
                 ├─────────────────────┤
                 │ Ingestion           │
                 │ Normalization       │
                 │ Feature Extraction  │
                 │ Anomaly Detection   │
                 │ Correlation         │
                 │ Classification      │
                 │ Graph Analysis      │
                 │ Playbook Engine     │
                 └──────────┬──────────┘
                            │
                 ┌──────────▼──────────┐
                 │ Security Knowledge  │
                 │                     │
                 │ MITRE ATT&CK        │
                 │ MITRE D3FEND        │
                 │ Log Corpus          │
                 └─────────────────────┘
```

---

## Repository Structure

```text
Crib-Eyes/
├── api/
│   └── CRIB Eye/                 # Bruno API collection
│
├── backend/
│   ├── api/                      # FastAPI route modules
│   ├── data/                     # ATT&CK, D3FEND and test data
│   ├── reference_scripts/        # Ingestion, normalization and utility scripts
│   ├── scripts/                  # Dataset/database setup scripts
│   ├── services/                 # Core analysis services
│   ├── tests/                    # Backend tests and bulk-ingestion utilities
│   ├── main.py                   # FastAPI application entry point
│   ├── compose.yml               # Container configuration
│   ├── pyproject.toml
│   └── README.md
│
├── docs/
│   ├── superpowers/
│   │   ├── plans/
│   │   └── specs/
│   └── ...
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── views/
│   │   └── ...
│   ├── package.json
│   └── README.md
│
├── logs_corpus/
│   ├── structured/
│   ├── unstructured/
│   ├── reference_examples/
│   ├── optional_artifacts/
│   └── README.md
│
├── assignment_corpus/
├── README.md
└── skills-lock.json
```

---

## Technology Stack

### Backend

* Python
* FastAPI
* `uv`
* Docker / Docker Compose
* Elasticsearch
* Pydantic

### Frontend

* React
* TypeScript
* Vite
* Tailwind CSS

### Security & Threat Intelligence

* MITRE ATT&CK
* MITRE D3FEND
* ECS (Elastic Common Schema)

### Analysis

* Statistical feature extraction
* Anomaly detection
* Event correlation
* Rule/knowledge-based threat classification
* Local LLM-assisted classification and analysis

---

## Getting Started

### Prerequisites

Install:

* Python
* [`uv`](https://docs.astral.sh/uv/)
* Docker
* Docker Compose
* Node.js / npm

---

### Backend

Navigate to the backend:

```bash
cd backend
```

Start the required services:

```bash
docker compose up -d
```

Start the FastAPI server:

```bash
uv run uvicorn main:app --host 0.0.0.0 --port 8000
```

The API will be available at:

```text
http://localhost:8000
```

---

## Testing the API

The repository contains a Bruno API collection under:

```text
api/CRIB Eye/
```

The collection includes requests for:

* Log ingestion
* Reading ingested logs
* Feature extraction
* Feature retrieval
* Anomaly detection
* Threat classification
* Entity graph visualization
* Test data insertion

Import the collection into Bruno after starting the backend services.

---

## Example: Ingesting a Dataset

A sample dataset is provided under:

```text
logs_corpus/structured/cloud/datasets/
```

For example:

```text
logs_corpus/
└── structured/
    └── cloud/
        └── datasets/
            └── attack_techniques/
                └── T1078/
                    └── aws_createaccesskey/
                        └── aws_cloudtrail_events.json
```

The dataset can be submitted to the ingestion endpoint:

```text
POST /ingest
```

using the `file` multipart form field.

After ingestion, the data can be passed through the feature extraction, anomaly detection, correlation, and classification stages.

---

## API Endpoints

Some of the available backend operations include:

| Endpoint                               | Purpose                                                |
| -------------------------------------- | ------------------------------------------------------ |
| `POST /ingest`                         | Ingest a security-log file                             |
| `POST /features/extract`               | Extract features from ingested data                    |
| `GET /features/latest`                 | Retrieve the latest extracted features                 |
| `POST /features/detect`                | Run anomaly detection                                  |
| `POST /classify/direct`                | Classify a cluster                                     |
| `GET /api/v1/entities/graph/visualize` | Generate entity graph visualization                    |
| `POST /generate/{cluster_id}`          | Generate a playbook for a cluster                      |
| `POST /generate/batch`                 | Generate a consolidated playbook for selected clusters |
| `POST /generate/all`                   | Generate a playbook for all active clusters            |

---

## Clearing Test Data

The backend provides reference scripts for managing test data.

To clear the ECS-related test state:

```bash
uv run reference_scripts/ecs_clear.py
```

A script for clearing all ECS data is also provided:

```bash
uv run reference_scripts/ecs_clear_all.py
```

---

## Log Corpus

The `logs_corpus/` directory contains the datasets used to exercise the platform.

It is organized into:

```text
logs_corpus/
├── structured/
├── unstructured/
├── reference_examples/
└── optional_artifacts/
```

The corpus includes attack-technique datasets and suspicious-behavior datasets spanning cloud, identity, endpoint, network, web, AI, and security-alert telemetry.

The corpus is intended for **testing and research within the project**, not as a production threat-intelligence feed.

---

## Development

Backend services are separated by responsibility under:

```text
backend/services/
```

Notable components include:

```text
ecs_pipeline.py
feature_extraction.py
anomaly_detection.py
correlation.py
threat_classifier.py
agent_classifier.py
graph_service.py
mitre_tools.py
playbook_engine.py
attack_kb.py
```

The frontend exposes corresponding stages through dedicated views for ingestion, normalization, observations, anomaly analysis, MITRE mapping, mitigation review, and playbook generation.

---

## Project Workflow

A typical analysis session looks like:

```text
1. Start infrastructure
        ↓
2. Start FastAPI backend
        ↓
3. Upload / ingest logs
        ↓
4. Normalize events into ECS
        ↓
5. Extract behavioral features
        ↓
6. Detect anomalous activity
        ↓
7. Correlate related events
        ↓
8. Classify suspicious clusters
        ↓
9. Map activity to MITRE ATT&CK
        ↓
10. Identify defensive mappings
        ↓
11. Explore entity relationships
        ↓
12. Generate an investigation / response playbook
```

---


