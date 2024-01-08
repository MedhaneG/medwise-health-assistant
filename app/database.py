import sqlite3
from datetime import datetime

def get_db():
    conn = sqlite3.connect("medwise.db")
    conn.execute("CREATE TABLE IF NOT EXISTS messages (id INTEGER PRIMARY KEY, conversation_id TEXT, role TEXT, content TEXT, created_at TEXT)")
    return conn

def save_message(conversation_id: str, role: str, content: str):
    db = get_db()
    db.execute("INSERT INTO messages (conversation_id, role, content, created_at) VALUES (?, ?, ?, ?)", (conversation_id, role, content, datetime.now().isoformat()))
    db.commit()
    db.close()

def get_conversations(conversation_id: str):
    db = get_db()
    rows = db.execute("SELECT role, content, created_at FROM messages WHERE conversation_id = ? ORDER BY created_at", (conversation_id,)).fetchall()
    db.close()
    return [{"role": r[0], "content": r[1], "timestamp": r[2]} for r in rows]


# Connection pool

# Thread safety
