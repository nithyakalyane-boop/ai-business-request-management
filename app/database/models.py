from app.database.db import get_db_connection


def create_tables():
    """
    Create the business requests table if it
    does not already exist.
    """

    connection = get_db_connection()

    try:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS business_requests (
                request_id INTEGER PRIMARY KEY AUTOINCREMENT,
                original_request TEXT NOT NULL,
                summary TEXT NOT NULL,
                category TEXT NOT NULL,
                priority TEXT NOT NULL,
                department TEXT NOT NULL,
                expected_action TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'Pending',
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        """)

        connection.commit()

        print("Business requests table created successfully!")

    finally:
        connection.close()


if __name__ == "__main__":
    create_tables()
