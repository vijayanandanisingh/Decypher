# DECYPHER
### Deceive. Detect. Defend.

**An AI-Assisted Cyber Deception and Threat Intelligence Platform**

DECYPHER is a cybersecurity project developed as part of **Project Doomsday – The Multiverse Protocol**. It demonstrates how simulated digital assets, event monitoring, rule-based threat detection and AI-assisted analysis can help identify and investigate suspicious digital interactions.

The platform uses controlled decoy environments to generate security signals, organize events and alerts, and provide useful context for incident investigation.

---

## 1. Problem Statement

Traditional cybersecurity monitoring systems face several challenges:

- **Delayed Threat Detection:** Suspicious interactions may go unnoticed.
- **Limited Visibility:** Security activity can be scattered across different systems.
- **Reactive Security:** Investigations may begin only after suspicious activity escalates.
- **Complex Investigation:** Raw event data can be difficult to interpret.
- **Lack of Context:** Security teams may need additional information to understand an incident.

DECYPHER explores how cyber deception and AI-assisted analysis can improve threat visibility and support incident investigation.

## 2. Proposed Solution

DECYPHER is designed around simulated decoy assets that help identify noteworthy interactions and generate information for further investigation.

### Key Features

**Simulated Decoy Assets**

Creates fictional digital assets such as:
- Fake Admin Portal
- Fake Confidential Document
- Fake Database

**Event Monitoring**

Captures structured metadata when simulated decoy assets are accessed or interacted with.

**Rule-Based Threat Detection**

Uses predefined detection rules to identify noteworthy interactions and classify their severity.

**Automated Alert Generation**

Converts detected activity into structured alerts for further investigation.

**AI-Assisted Threat Intelligence**

Uses Google Gemini to provide incident explanations and recommended next steps.

**Centralized Security Dashboard**

Provides a unified interface for viewing decoy assets, events, alerts and incidents.

## 3. System Architecture

The intended DECYPHER workflow follows a modular architecture:

```mermaid
flowchart TD
    A["Simulated Decoy Assets"] --> B["Interaction / Event Capture"]
    B --> C["Detection Engine"]
    C --> D["Risk Scoring and Alert Generation"]
    D --> E["FastAPI Backend"]
    E <--> F[("SQLite Database")]
    E <--> G["Google Gemini AI"]
    E --> H["Frontend Dashboard"]
    G --> E
```

### Workflow Explanation

1. **Decoy Assets:** Simulated digital assets are made available in the controlled environment.
2. **Event Capture:** Interactions generate structured event metadata.
3. **Detection Engine:** Predefined rules evaluate events and identify noteworthy activity.
4. **Alert Generation:** Detected activity is converted into structured alerts with severity classifications.
5. **Backend Processing:** FastAPI handles API communication and coordinates application data.
6. **Database Storage:** SQLite stores decoys, events, alerts and incident information.
7. **AI Analysis:** Gemini processes relevant incident information to generate explanations and recommendations.
8. **Dashboard:** The frontend presents information to users for monitoring and investigation.

## 4. Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| Database | SQLite |
| Detection Engine | Python-based rule engine |
| AI Integration | Google Gemini API |
| API Communication | REST APIs |
| Version Control | Git and GitHub |

## 5. Project Structure

The project follows a modular structure:

```text
DECYPHER/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   └── requirements.txt
│
├── detection/
│   └── decoys.py
│
├── frontend/
│   ├── index.html
│   ├── css/
│   └── js/
│
├── .gitignore
└── README.md
```

Additional modules may be added as development and integration progress.

The virtual environment (`.venv`) and local database files are not intended to be committed to the repository.

## 6. Backend API Endpoints

The FastAPI backend provides endpoints for interacting with the platform.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend welcome endpoint |
| GET | `/health` | Check backend status |
| GET | `/decoys` | Retrieve available decoy assets |
| POST | `/events` | Record an event |
| GET | `/events` | Retrieve recorded events |
| GET | `/alerts` | Retrieve alerts |
| GET | `/incidents` | Retrieve incidents |
| GET | `/incidents/{incident_id}` | Retrieve a specific incident |
| PATCH | `/incidents/{incident_id}` | Update incident status |

The incident status endpoint supports `open`, `investigating` and `resolved` statuses.

Additional endpoints and integrations can be introduced as the project evolves.

## 7. Getting Started

### Prerequisites

Ensure that the following are installed:

- Python
- Git
- Visual Studio Code (recommended)

### Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate to the project directory:

```bash
cd DECYPHER
```

### Step 2: Set Up the Backend

Navigate into the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

### Step 3: Run the Backend Server

```bash
uvicorn main:app --reload
```

The backend server will run locally at:

`http://127.0.0.1:8000`

### Step 4: Explore the API

FastAPI provides interactive API documentation at:

`http://127.0.0.1:8000/docs`

## 8. Current Development Status

The project is being developed through separate frontend, backend, detection and AI integration components.

The backend foundation includes:

- FastAPI application setup.
- SQLite database initialization.
- Database tables for decoys, events, alerts and incidents.
- Event creation and retrieval APIs.
- Incident retrieval and status update APIs.

The remaining components are being developed and integrated, including the detection engine, automated alert pipeline, Gemini analysis workflow and frontend integration.

## 9. Future Scope

DECYPHER can be extended with the following capabilities:

- Advanced behavioural analytics and anomaly detection.
- A larger ecosystem of simulated decoy assets.
- Integration with external threat intelligence feeds.
- Enhanced AI-powered incident analysis.
- Scalable database solutions such as PostgreSQL.
- Cloud deployment and improved accessibility.
- Role-based access control.
- Enterprise-level security integrations.

## 10. Responsible Use

DECYPHER is designed as a controlled cybersecurity demonstration for defensive learning and experimentation.

- All decoy assets are fictional and simulated.
- Testing should take place only in authorized, isolated environments.
- Real credentials and confidential user information must not be collected.
- The platform should not be used to target real systems without authorization.
- Simulated containment actions do not represent actual device or network isolation.

An interaction with a decoy is a signal for investigation, not proof of malicious intent.

## 11. Project Information

**Project Name:** DECYPHER  
**Tagline:** Deceive. Detect. Defend.  
**Event:** Project Doomsday – The Multiverse Protocol  
**Domain:** Cybersecurity  
**Project Type:** AI-Assisted Cyber Deception and Threat Intelligence Platform

---

<p align="center">

**DECYPHER**

*Turning suspicious interactions into actionable security insights.*

**Deceive. Detect. Defend.**

</p>
