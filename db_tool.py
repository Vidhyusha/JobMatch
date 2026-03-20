import sqlite3
from datetime import datetime
from config import DB_FILE

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS candidates (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT,
        score INTEGER,
        strengths TEXT,
        gaps TEXT,
        created_at TEXT
    )
    """)
    conn.commit()
    conn.close()

def db_tool(action, candidate=None, score=None, strengths=None, gaps=None, limit=3):

    conn = sqlite3.connect(DB_FILE)
    cur = conn.cursor()

    # ---------------- INSERT / UPDATE ----------------
    if action == "INSERT":

        cur.execute("SELECT id FROM candidates WHERE name=?", (candidate,))
        existing = cur.fetchone()

        if existing:
            # UPDATE
            cur.execute("""
                UPDATE candidates 
                SET score=?, strengths=?, gaps=?, created_at=?
                WHERE name=?
            """, (
                score,
                ",".join(strengths),
                ",".join(gaps),
                datetime.now().isoformat(),
                candidate
            ))
        else:
            # INSERT
            cur.execute(
                "INSERT INTO candidates VALUES (NULL,?,?,?,?,?)",
                (candidate, score, ",".join(strengths), ",".join(gaps), datetime.now().isoformat())
            )

        conn.commit()
        conn.close()
        return "Saved successfully"

    # ---------------- SELECT ----------------
    elif action == "SELECT":
        cur.execute("SELECT * FROM candidates WHERE name=? ORDER BY id DESC LIMIT 1", (candidate,))
        res = cur.fetchone()
        conn.close()
        return res if res else "No record found"

    # ---------------- LIST ----------------
    elif action == "LIST":
        cur.execute("SELECT name, score, created_at FROM candidates")
        res = cur.fetchall()
        conn.close()
        return res if res else "No candidates in the database yet"

    # ---------------- TOP ----------------
    elif action == "TOP":
        cur.execute("SELECT name, score FROM candidates ORDER BY score DESC LIMIT ?", (limit,))
        res = cur.fetchall()
        conn.close()
        return res

    # ---------------- DELETE ----------------
    elif action == "DELETE":
        cur.execute("SELECT * FROM candidates WHERE name=?", (candidate,))
        exists = cur.fetchone()

        if exists:
            cur.execute("DELETE FROM candidates WHERE name=?", (candidate,))
            conn.commit()
            conn.close()
            return f"Deleted {candidate}"

        conn.close()
        return "No record found for that candidate"

    # ---------------- INVALID ----------------
    conn.close()
    return "Invalid action"