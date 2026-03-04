import sqlite3

DB_PATH = "data/netscan.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS devices (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        ip TEXT,
        first_seen TEXT,
        last_seen TEXT
    )
    """)

    conn.commit()
    conn.close()