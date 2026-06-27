import sqlite3


def init_db():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS quotes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT,
            author TEXT
        )
    """)

    conn.commit()
    conn.close()


def insert_quote(quote, author):
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO quotes (quote, author) VALUES (?, ?)",
        (quote, author)
    )

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect("quotes.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT quote, author FROM quotes ORDER BY id DESC"
    )

    history = cursor.fetchall()

    conn.close()

    return history