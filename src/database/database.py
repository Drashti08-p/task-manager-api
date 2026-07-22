import sqlite3
from pathlib import Path

DATABASE_PATH = Path("src/storage/tasks.db")


def get_connection():
    """
    Create and return a SQLite database connection.
    """
    connection = sqlite3.connect(DATABASE_PATH)

    # Makes rows behave like dictionaries
    connection.row_factory = sqlite3.Row

    return connection

def initialize_database():
    """
    Create the tasks table if it does not exist.
    """

    connection = get_connection()
    cursor = connection.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT NOT NULL,       
            priority TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()