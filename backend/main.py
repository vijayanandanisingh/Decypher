
from fastapi import FastAPI, HTTPException
from database import get_connection

app = FastAPI(title="DECYPHER Backend")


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
