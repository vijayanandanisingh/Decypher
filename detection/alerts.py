import json
import uuid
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

    file_path = Path(__file__).with_name("alerts.json")

    if file_path.exists():
        with open(file_path, "r") as file:
            existing_alerts = json.load(file)
    else:
        existing_alerts = []

    existing_alerts.extend(alerts)

    with open(file_path, "w") as file:
        json.dump(existing_alerts, file, indent=4)

    print("Alerts successfully saved!")
# Test alert generation

if __name__ == "__main__":

    generated_alerts = generate_alerts()

    save_alerts(generated_alerts)

    for alert in generated_alerts:
        print(alert)