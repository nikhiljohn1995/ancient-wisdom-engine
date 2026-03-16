import sqlite3

def get_conn():
    conn = sqlite3.connect("posts.db")
    conn.execute("""
    CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        prompt TEXT,
        generated_text TEXT,
        status TEXT,
        image_path TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """)
    return conn