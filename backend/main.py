import json
import sys
import logging
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from ai.analyzer import analyze_incident
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from database import get_connection, initialize_database
from pydantic import BaseModel

app = FastAPI(title="DECYPHER Backend")
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://decypher-wpg7.onrender.com"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST", "PATCH", "OPTIONS"],
    allow_headers=["Content-Type"],
)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

initialize_database()
class Event(BaseModel):
    event_id: str
    decoy_id: str
    decoy_name: str
    action: str
    timestamp: str
    status: str
class Alert(BaseModel):
    alert_id: str
    timestamp: str
    risk_score: int
    severity: str
    reasons: list[str]    



class Alert(BaseModel):
    alert_id: str
    timestamp: str
    risk_score: int
    severity: str
    reasons: list[str]


def format_incident(row):
    incident = dict(row)

    if incident.get("ai_analysis"):
        try:
            incident["ai_analysis"] = json.loads(
                incident["ai_analysis"]
            )
        except (json.JSONDecodeError, TypeError):
            incident["ai_analysis"] = None

    return incident



@app.get("/")
def home():
    return {"message": "Welcome to DECYPHER Backend!"}


@app.get("/health")
def health():
    return {"status": "running"}


@app.get("/decoys")
def get_decoys():
    connection = get_connection()
    try:
        rows = connection.execute(
            "SELECT * FROM decoys"
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        connection.close()


@app.get("/alerts")
def get_alerts():
    connection = get_connection()

    try:
        rows = connection.execute(
            "SELECT * FROM alerts ORDER BY id DESC"
        ).fetchall()

        alerts = []

        for row in rows:
            alert = dict(row)

            try:
                alert["reasons"] = json.loads(
                    alert["reasons"] or "[]"
                )
            except (json.JSONDecodeError, TypeError):
                alert["reasons"] = []

            alerts.append(alert)

        return alerts

    finally:
        connection.close()


@app.post("/alerts")
def create_alert(alert: Alert):
    connection = get_connection()

    try:
        existing_alert = connection.execute(
            "SELECT id FROM alerts WHERE alert_id = ?",
            (alert.alert_id,)
        ).fetchone()

        if existing_alert:
            return {
                "message": "Alert already exists",
                "alert_id": alert.alert_id
            }

        cursor = connection.execute(
            """
            INSERT INTO alerts (
                alert_id, timestamp, risk_score,
                severity, reasons, message
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                alert.alert_id,
                alert.timestamp,
                alert.risk_score,
                alert.severity,
                json.dumps(alert.reasons),
                ", ".join(alert.reasons)
            )
        )

        alert_db_id = cursor.lastrowid

        incident_data = {
            "incident_id": f"INC-{alert.alert_id}",
            "title": "Suspicious decoy interaction",
            "description": ", ".join(alert.reasons),
            "severity": alert.severity,
            "status": "open",
            "timestamp": alert.timestamp
        }

        cursor = connection.execute(
            """
            INSERT INTO incidents (
                alert_id, title, description,
                severity, status, ai_analysis, timestamp
            )
            VALUES (?, ?, ?, ?, ?, NULL, ?)
            """,
            (
                alert_db_id,
                incident_data["title"],
                incident_data["description"],
                alert.severity,
                "open",
                alert.timestamp
            )
        )

        incident_id = cursor.lastrowid
        connection.commit()

    except Exception:
        connection.rollback()
        logger.exception("Could not save alert and incident")
        raise HTTPException(
            status_code=500,
            detail="Could not save alert and incident"
        )

    finally:
        connection.close()

    incident_data["incident_id"] = incident_id

    alert_data = {
        "id": alert_db_id,
        "alert_id": alert.alert_id,
        "risk_score": alert.risk_score,
        "severity": alert.severity,
        "reasons": alert.reasons
    }

    ai_result = None

    try:
        ai_result = analyze_incident({
            "incident": incident_data,
            "alert": alert_data
        })

        connection = get_connection()

        try:
            connection.execute(
                "UPDATE incidents SET ai_analysis = ? WHERE id = ?",
                (json.dumps(ai_result), incident_id)
            )
            connection.commit()

        finally:
            connection.close()

    except Exception:
        logger.exception(
            "AI analysis failed for incident %s",
            incident_id
        )

    return {
        "message": "Alert and incident created successfully",
        "alert_id": alert.alert_id,
        "incident_id": incident_id,
        "ai_analysis": ai_result
    }


@app.get("/incidents")
def get_incidents():
    connection = get_connection()

    try:
        rows = connection.execute(
            "SELECT * FROM incidents ORDER BY id DESC"
        ).fetchall()

        return [format_incident(row) for row in rows]

    finally:
        connection.close()

@app.get("/incidents")
def get_incidents():
    connection = get_connection()

    try:
        rows = connection.execute(
            "SELECT * FROM incidents ORDER BY timestamp DESC"
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        connection.close()
@app.get("/incidents/{incident_id}")
def get_incident(incident_id: int):
    connection = get_connection()

    try:
        row = connection.execute(
            "SELECT * FROM incidents WHERE id = ?",
            (incident_id,)
        ).fetchone()

        if row is None:
            raise HTTPException(
                status_code=404,
                detail="Incident not found"
            )

        return format_incident(row)

    finally:
        connection.close()


@app.patch("/incidents/{incident_id}")
def update_incident_status(
    incident_id: int,
    status: str
):
    allowed_statuses = [
        "open",
        "investigating",
        "resolved"
    ]

    if status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid status"
        )

    connection = get_connection()

    try:
        cursor = connection.execute(
            "UPDATE incidents SET status = ? WHERE id = ?",
            (status, incident_id)
        )

        connection.commit()

        if cursor.rowcount == 0:
            raise HTTPException(
                status_code=404,
                detail="Incident not found"
            )

        return {
            "message": "Incident status updated successfully",
            "incident_id": incident_id,
            "status": status
        }

    finally:
        connection.close()


@app.post("/events")
def create_event(event: Event):
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO events (
                event_id, decoy_id, decoy_name,
                action, timestamp, status
            )
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                event.event_id,
                event.decoy_id,
                event.decoy_name,
                event.action,
                event.timestamp,
                event.status
            )
        )

        connection.commit()

        return {
            "message": "Event stored successfully",
            "event_id": event.event_id
        }
    except Exception as e:
        connection.rollback()
        logger.exception("Could not store event")
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    finally:
        connection.close()


@app.get("/events")
def get_events():
    connection = get_connection()

    try:
        rows = connection.execute(
            "SELECT * FROM events ORDER BY timestamp DESC"
        ).fetchall()

        return [dict(row) for row in rows]

    finally:
        connection.close()