import json
import requests 

from pathlib import Path
from datetime import datetime, timedelta
# Load recorded events from events.json

def load_events():
    url = "http://127.0.0.1:8000/events"

    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        return response.json()

    except requests.exceptions.RequestException as error:
        print("Could not retrieve events from backend:", error)
        return []

# Detect repeated interactions with the same decoy

def detect_repeated_interactions(events, threshold=3):

    decoy_counts = {}

    for event in events:
        decoy_id = event["decoy_id"]

        if decoy_id in decoy_counts:
            decoy_counts[decoy_id] += 1
            
        else:
            decoy_counts[decoy_id] = 1

    suspicious_decoys = []

    for decoy_id, count in decoy_counts.items():
        if count >= threshold:
            suspicious_decoys.append({
                "decoy_id": decoy_id,
                "interaction_count": count,
                "reason": "Repeated interactions with the same decoy"
            })

    return suspicious_decoys
# Calculate risk score based on detected activity

def calculate_risk_score(repeated_count, multiple_decoys=False, rapid_activity=False):

    risk_score = 0

    if repeated_count >= 3:
        risk_score += 30

    if multiple_decoys:
        risk_score += 20

    if rapid_activity:
        risk_score += 30

    return risk_score
# Classify severity based on risk score

def classify_severity(risk_score):

    if risk_score >= 70:
        return "Critical"

    elif risk_score >= 50:
        return "High"

    elif risk_score >= 30:
        return "Medium"

    else:
        return "Low"
# Detect interactions with multiple different decoys

def detect_multiple_decoys(events):

    decoy_ids = set()

    for event in events:
        decoy_ids.add(event["decoy_id"])

    return len(decoy_ids) >= 2
# Detect several interactions within 60 seconds

def detect_rapid_activity(events, threshold=5, window_seconds=60):

    timestamps = []

    for event in events:
        try:
            timestamp = datetime.fromisoformat(event["timestamp"])
            timestamps.append(timestamp)
        except (KeyError, ValueError, TypeError):
            continue

    timestamps.sort()

    for i in range(len(timestamps)):
        count = 0

        for j in range(i, len(timestamps)):
            difference = (timestamps[j] - timestamps[i]).total_seconds()

            if difference <= window_seconds:
                count += 1
            else:
                break

        if count >= threshold:
            return True

    return False    