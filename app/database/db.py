import sqlite3
from pathlib import Path

#Define project root directory
BASE_DIR = Path(__file__).resolve().parents[2]

#Define the database file location

DB_PATH = BASE_DIR / "data" /"business_requests.db"

def get_db_connection():

    """
    Create and return a SQLite database connection.
    """

    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection
