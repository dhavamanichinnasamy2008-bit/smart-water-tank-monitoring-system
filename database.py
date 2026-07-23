import sqlite3

# Connect to the database
connection = sqlite3.connect("water_tank.db")

# Create a cursor
cursor = connection.cursor()

# Create the table
cursor.execute("""
CREATE TABLE IF NOT EXISTS water_level (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    level INTEGER,
    motor_status TEXT,
    tank_status TEXT,
    date TEXT,
    time TEXT
)
""")

# Save the changes
connection.commit()

# Close the database
connection.close()

print("Database created successfully!")