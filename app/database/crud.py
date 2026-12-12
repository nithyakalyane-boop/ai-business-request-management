from app.database.db import get_db_connection


def save_request(processed_request: dict) -> int:
    """
    Save an AI-processed business request
    into the SQLite database.

    Return the generated request ID.
    """

    connection = get_db_connection()

    try:
        classification = processed_request["classification"]

        cursor = connection.execute("""
            INSERT INTO business_requests (
                original_request,
                summary,
                category,
                priority,
                department,
                expected_action
            )
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            processed_request["original_request"],
            processed_request["summary"],
            classification["category"],
            classification["priority"],
            classification["department"],
            classification["expected_action"]
        ))

        connection.commit()

        return cursor.lastrowid

    finally:
        connection.close()


def get_request_by_id(request_id: int):
    """
    Retrive a business request using its unique ID.

    """

    connection = get_db_connection()

    try:
        row = connection.execute("""
                                 SELECT *
                                 FROM business_requests
                                 WHERE request_id = ?
                                 """, (request_id,)).fetchone()
        if row is None:
            return None

        return {
            "request_id": row["request_id"],
            "original_request": row["original_request"],
            "summary" : row["summary"],
            "classification": {
                "category": row["category"],
                "priority": row["priority"],
                "department": row["department"],
                "expected_action": row["expected_action"]
            },
            "status": row["status"],
            "created_at": row["created_at"]

        }

    finally:
        connection.close()

def get_all_requests():
    """
    Retrieve all business requests stored
    in the SQLite database.
    """

    connection = get_db_connection()

    try:
        rows = connection.execute("""
                                  SELECT *
                                  FROM business_requests
                                  ORDER BY request_id DESC
                                  """).fetchall()

        requests =[]
        for row in rows:
            requests.append({
                "request_id" : row["request_id"],
                "original_request": row["original_request"],
                "summary": row["summary"],
                "classification": {
                    "category": row["category"],
                    "priority": row["priority"],
                    "department": row["department"],
                    "expected_action" : row["expected_action"]
                },
                "status" : row["status"],
                "created_at" : row["created_at"]
            })

        return requests
    finally:
        connection.close()


if __name__ == "__main__":

    sample_request = {
        "original_request": "My laptop is not working.",
        "summary": "Employee requires laptop support.",
        "classification": {
            "category": "IT",
            "priority": "Medium",
            "department": "IT Support",
            "expected_action": "Investigate and repair laptop."
        }
    }

    request_id = save_request(sample_request)

    print("Request saved successfully!")
    print("Generated Request ID:", request_id)
