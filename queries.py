import sqlite3

def get_connection():

    connection = sqlite3.connect("robots.db")
    connection.row_factory = sqlite3.Row

    return connection

def get_robots():
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
            SELECT *
            FROM robots
            ORDER BY id
        """)

        results = cursor.fetchall()

        robots = []

        for row in results:
            robots.append(dict(row))

        return robots
    finally:
        connection.close()

def get_robot_by_id(robot_id: int):
    connection = get_connection()

    try:
        cursor = connection.cursor()

        cursor.execute("""
        SELECT *
        FROM robots
        WHERE id = ?
        """, (robot_id,))

        result = cursor.fetchone()

        if result is None:
            return None

        return dict(result)

    finally:
        connection.close()

if __name__ == "__main__":
    print(get_robots())
    print(get_robot_by_id(3))
    print(get_robot_by_id(99))