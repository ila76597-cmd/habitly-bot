import sqlite3

def get_db():
    return sqlite3.connect("habits.db")

def init_db():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            first_name TEXT,
            premium_until DATE,
            trial_used BOOLEAN DEFAULT 0,
            start_date DATE
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS habits (
            id INTEGER PRIMARY KEY,
            user_id INTEGER,
            name TEXT,
            created_at DATE
        )
    """)
    cur.execute("""
        CREATE TABLE IF NOT EXISTS completions (
            id INTEGER PRIMARY KEY,
            habit_id INTEGER,
            date DATE
        )
    """)
    conn.commit()
    conn.close()