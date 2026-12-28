import json
import uuid
from datetime import datetime
from pathlib import Path
# DECypher - Decoy Management

# List of all simulated decoy assets

DECOYS = [

    {
        "id": "DEC001",
        "name": "Fake Admin Portal",
        "type": "admin_portal",
        "description": "A simulated administrator login portal",
        "status": "active"
    },

    {
        "id": "DEC002",
        "name": "Fake Confidential Document",
        "type": "document",
        "description": "A fictional confidential company document",
        "status": "active"
    },

    {
        "id": "DEC003",
        "name": "Fake Database",
        "type": "database",
        "description": "A simulated database containing fictional records",
        "status": "active"
    }

]


# Function to retrieve all decoys

def get_all_decoys():
    return DECOYS


# Function to find a decoy using its ID

def get_decoy_by_id(decoy_id):

    for decoy in DECOYS:

        if decoy["id"] == decoy_id:
            return decoy

    return None
# Display all available decoys

print("Welcome to DECypher!")
print("----------------------")

for decoy in get_all_decoys():
    print("ID:", decoy["id"])
    print("Name:", decoy["name"])
    print("Type:", decoy["type"])
    print("Status:", decoy["status"])
    print("----------------------")

# Function to record and save interactions

def record_interaction(decoy_id, action):

    decoy = get_decoy_by_id(decoy_id)

    if decoy is None:
        print("Decoy not found!")
        return

    # Create an event record
    event = {
        "event_id": str(uuid.uuid4())[:8],
        "decoy_id": decoy_id,
        "decoy_name": decoy["name"],
        "action": action,
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "status": "suspicious"
    }

    # Location of event log file
    file_path = Path(__file__).with_name("events.json")

    # Load existing events
    if file_path.exists():
        with open(file_path, "r") as file:
            events = json.load(file)
    else:
        events = []

    # Add new event
    events.append(event)

    # Save events
    with open(file_path, "w") as file:
        json.dump(events, file, indent=4)

    print("Suspicious Interaction Detected!")
    print("Event ID:", event["event_id"])
    print("Decoy:", event["decoy_name"])
    print("Action:", event["action"])
    print("Time:", event["timestamp"])
    print("Event successfully saved!")

