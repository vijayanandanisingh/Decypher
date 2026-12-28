import json
import uuid
import requests 

from pathlib import Path
from datetime import datetime
from detection_engine import (
    load_events,
    detect_repeated_interactions,
    detect_multiple_decoys,
    detect_rapid_activity,
    calculate_risk_score,
    classify_severity
)
# Generate security alerts from detected suspicious activity

def generate_alerts():

    events = load_events()

    if not events:
        print("No events found.")
        return []

    repeated = detect_repeated_interactions(events)
    multiple_decoys = detect_multiple_decoys(events)
    rapid_activity = detect_rapid_activity(events)

    alerts = []

    if repeated or multiple_decoys or rapid_activity:

        repeated_count = sum(
            item["interaction_count"] for item in repeated
        )

        risk_score = calculate_risk_score(
            repeated_count,
            multiple_decoys,
            rapid_activity
        )

        severity = classify_severity(risk_score)

        alert = {
            "alert_id": str(uuid.uuid4())[:8],
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "risk_score": risk_score,
            "severity": severity,
            "reasons": [
                item["reason"] for item in repeated
            ]
        }

        if multiple_decoys:
            alert["reasons"].append("Multiple different decoys accessed")

        if rapid_activity:
            alert["reasons"].append("Rapid interactions detected")

        alerts.append(alert)

    return alerts

# Save generated alerts to alerts.json

def save_alerts(alerts):

    if not alerts:
        print("No new alerts generated.")
        return

    backend_url = "http://127.0.0.1:8000/alerts"

    for alert in alerts:
        try:
            response = requests.post(
                backend_url,
                json=alert,
                timeout=5
            )

            response.raise_for_status()

            print("Alert successfully saved to database!")
            print("Backend response:", response.json())

        except requests.exceptions.RequestException as error:
            print("Could not send alert to backend.")
            print("Error:", error)
# Test alert generation

if __name__ == "__main__":

    generated_alerts = generate_alerts()

    save_alerts(generated_alerts)

    for alert in generated_alerts:
        print(alert)