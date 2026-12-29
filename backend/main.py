import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from ai.analyzer import analyze_incident
from fastapi import FastAPI, HTTPException
from database import get_connection,initialize_database
from pydantic import BaseModel

app = FastAPI(title="DECYPHER Backend")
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


@app.get("/")
def home():
    return {"message": "Welcome to DECYPHER Backend!"}


@app.get("/health")
def health():
    return {"status": "running"}


@app.get("/decoys")
def get_decoys():
    connection = get_connection()
    rows = connection.execute("SELECT * FROM decoys").fetchall()
    connection.close()

    return [dict(row) for row in rows]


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

            if alert.get("reasons"):
                try:
                    alert["reasons"] = json.loads(alert["reasons"])
                except (json.JSONDecodeError, TypeError):
                    alert["reasons"] = []

            else:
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

        alert_data = {
            "id": alert_db_id,
            "alert_id": alert.alert_id,
            "risk_score": alert.risk_score,
            "severity": alert.severity,
            "reasons": alert.reasons
        }

        ai_result = analyze_incident({
            "incident": incident_data,
            "alert": alert_data
        })

        connection.execute(
            """
            INSERT INTO incidents (
                alert_id, title, description,
                severity, status, ai_analysis, timestamp
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (
                alert_db_id,
                incident_data["title"],
                incident_data["description"],
                alert.severity,
                "open",
                json.dumps(ai_result),
                alert.timestamp
            )
        )

        connection.commit()

        return {
            "message": "Alert and incident created successfully",
            "alert_id": alert.alert_id,
            "incident_id": incident_data["incident_id"],
            "ai_analysis": ai_result
        }

    except Exception as e:
        connection.rollback()
        raise HTTPException(status_code=400, detail=str(e))

    finally:
        connection.close()
        


@app.get("/incidents")
def get_incidents():
    connection = get_connection()
    rows = connection.execute("SELECT * FROM incidents").fetchall()
    connection.close()

    return [dict(row) for row in rows]


@app.get("/incidents/{incident_id}")
def get_incident(incident_id: int):
    connection = get_connection()

    row = connection.execute(
        "SELECT * FROM incidents WHERE id = ?",
        (incident_id,)
    ).fetchone()

    connection.close()

    if row is None:
        raise HTTPException(status_code=404, detail="Incident not found")

    return dict(row)


@app.patch("/incidents/{incident_id}")
def update_incident_status(incident_id: int, status: str):
    allowed_statuses = ["open", "investigating", "resolved"]

    if status not in allowed_statuses:
        raise HTTPException(
            status_code=400,
            detail="Invalid status"
        )

    connection = get_connection()

    cursor = connection.execute(
        "UPDATE incidents SET status = ? WHERE id = ?",
        (status, incident_id)
    )

    connection.commit()
    connection.close()

    if cursor.rowcount == 0:
        raise HTTPException(status_code=404, detail="Incident not found")

    return {
        "message": "Incident status updated successfully",
        "incident_id": incident_id,
        "status": status
    }

@app.post("/events")
def create_event(event: Event):
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO events (
                event_id,
                decoy_id,
                decoy_name,
                action,
                timestamp,
                status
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
        raise HTTPException(status_code=400, detail=str(e))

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