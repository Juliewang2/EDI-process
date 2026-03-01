# db/database.py
import sqlite3

def insert_data(data):
    conn = sqlite3.connect("edi.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS shipments(
        order_id TEXT,
        client TEXT,
        city TEXT,
        weight REAL,
        priority TEXT
    )
    """)

    for d in data:
        cur.execute("INSERT INTO shipments VALUES (?, ?, ?, ?, ?)",
                    (d["order_id"], d["client"], d["city"], d["weight"], d["priority"]))

    conn.commit()
    conn.close()