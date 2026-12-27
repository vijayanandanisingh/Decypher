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
