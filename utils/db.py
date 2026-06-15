import sqlite3


def create_database():

    conn = sqlite3.connect(
        "database/interview.db"
    )

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            email TEXT UNIQUE,
            password TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS interview_results(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            domain TEXT,
            question TEXT,
            answer TEXT,
            feedback TEXT
        )
    """)

    conn.commit()
    conn.close()


create_database()