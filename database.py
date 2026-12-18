import _sqlite3

connection = _sqlite3.connect("robots.db")

cursor = connection.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS robots (
        id INTEGER PRIMARY KEY CHECK(id > 0),
        battery INTEGER NOT NULL CHECK(battery BETWEEN 0 AND 100),
        status TEXT NOT NULL CHECK(status IN ('online', 'offline'))
    )
""")

robots = [
    (1, 85, "online"),
    (2, 15, "online"),
    (3, 60, "offline"),
    (4, 10, "online"),
    (5, 95, "online")
]

cursor.executemany("""
    INSERT INTO robots (id, battery, status)
    VALUES (?, ?, ?)
    ON CONFLICT(id) DO NOTHING
""", robots)

connection.commit()

cursor.execute("SELECT * FROM robots")

results = cursor.fetchall()

for robot in results:
    print(robot)

connection.close()