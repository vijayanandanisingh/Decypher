import json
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
    rows = connection.execute("SELECT * FROM alerts").fetchall()
    connection.close()

    return [dict(row) for row in rows]
@app.post("/alerts")
def create_alert(alert: Alert):
    connection = get_connection()

    try:
        connection.execute(
            """
            INSERT INTO alerts (
                alert_id,
                timestamp,
                risk_score,
                severity,
                reasons,
                message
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

        connection.commit()

        return {
            "message": "Alert stored successfully",
            "alert_id": alert.alert_id
        }

    except Exception as e:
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