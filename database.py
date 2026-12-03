import sqlite3

DATABASE = "database.db"


def create_database():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    # Emergency table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS emergencies (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            location TEXT NOT NULL,
            latitude REAL,
            longitude REAL,
            emergency_type TEXT NOT NULL,
            severity TEXT NOT NULL,
            description TEXT,
            traffic TEXT,
            eta INTEGER,
            risk TEXT,
            route TEXT,
            route_score INTEGER,
            status TEXT DEFAULT 'Open',
            user_name TEXT,
            user_phone TEXT
        )
    """)

    # Check emergency columns
    cursor.execute("PRAGMA table_info(emergencies)")
    columns = [column[1] for column in cursor.fetchall()]

    if "latitude" not in columns:
        cursor.execute("""
            ALTER TABLE emergencies
            ADD COLUMN latitude REAL
        """)

    if "longitude" not in columns:
        cursor.execute("""
            ALTER TABLE emergencies
            ADD COLUMN longitude REAL
        """)

    if "user_name" not in columns:
        cursor.execute("""
            ALTER TABLE emergencies
            ADD COLUMN user_name TEXT
        """)

    if "user_phone" not in columns:
        cursor.execute("""
            ALTER TABLE emergencies
            ADD COLUMN user_phone TEXT
        """)


    # Vehicle table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehicles (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            vehicle_number TEXT NOT NULL,
            vehicle_type TEXT DEFAULT 'Ambulance',
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            status TEXT DEFAULT 'Available',
            emergency_id INTEGER,
            driver_name TEXT,
            driver_phone TEXT
        )
    """)

    # Check vehicle columns
    cursor.execute("PRAGMA table_info(vehicles)")
    vehicle_columns = [column[1] for column in cursor.fetchall()]

    if "driver_name" not in vehicle_columns:
        cursor.execute("""
            ALTER TABLE vehicles
            ADD COLUMN driver_name TEXT
        """)

    if "driver_phone" not in vehicle_columns:
        cursor.execute("""
            ALTER TABLE vehicles
            ADD COLUMN driver_phone TEXT
        """)


    # Add sample vehicles only if table is empty
    cursor.execute("SELECT COUNT(*) FROM vehicles")
    vehicle_count = cursor.fetchone()[0]

    if vehicle_count == 0:

        vehicles = [
            (
                "AMB-101",
                "Ambulance",
                20.0059,
                73.7897,
                "Available",
                None,
                "Rahul Patil",
                "9876543210"
            ),
            (
                "AMB-102",
                "Ambulance",
                20.0150,
                73.7800,
                "Available",
                None,
                "Amit Shinde",
                "9876543211"
            ),
            (
                "FIRE-201",
                "Fire Vehicle",
                20.0200,
                73.8000,
                "Available",
                None,
                "Sagar Jadhav",
                "9876543212"
            )
        ]

        cursor.executemany("""
            INSERT INTO vehicles
            (
                vehicle_number,
                vehicle_type,
                latitude,
                longitude,
                status,
                emergency_id,
                driver_name,
                driver_phone
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, vehicles)


    connection.commit()
    connection.close()


if __name__ == "__main__":
    create_database()
    print("Database updated successfully!")