
import sqlite3

DATABASE_NAME = "decypher.db"

def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection

def initialize_database():
    connection = get_connection()

    # Table 1: Decoys
    connection.execute("""
        CREATE TABLE IF NOT EXISTS decoys (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            decoy_type TEXT NOT NULL,
            status TEXT DEFAULT 'active'
        )
    """)
    

    # Table 2: Events
    connection.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id TEXT UNIQUE NOT NULL,
            decoy_id TEXT NOT NULL,
            decoy_name TEXT NOT NULL,
            action TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    # Table 3: Alerts
    connection.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            event_id INTEGER,
            severity TEXT NOT NULL,
            message TEXT NOT NULL,
            status TEXT DEFAULT 'new',
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (event_id) REFERENCES events(id)
        )
    """)
    # Add new columns to support the detection engine
        
        
    existing_columns = [
            row["name"]
            for row in connection.execute("PRAGMA table_info(alerts)").fetchall()
        ]
    
    if "alert_id" not in existing_columns:
            connection.execute("ALTER TABLE alerts ADD COLUMN alert_id TEXT")
    
    if "risk_score" not in existing_columns:
            connection.execute("ALTER TABLE alerts ADD COLUMN risk_score INTEGER")
    
    if "reasons" not in existing_columns:
            connection.execute("ALTER TABLE alerts ADD COLUMN reasons TEXT")

    # Table 4: Incidents
    connection.execute("""
        CREATE TABLE IF NOT EXISTS incidents (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            alert_id INTEGER,
            title TEXT NOT NULL,
            description TEXT,
            severity TEXT,
            status TEXT DEFAULT 'open',
            ai_analysis TEXT,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (alert_id) REFERENCES alerts(id)
        )
    """)

    connection.commit()
    connection.close()

if __name__ == "__main__":
    initialize_database()
    print("DECYPHER database initialized successfully!")
