import sqlite3

connection = sqlite3.connect("water_tank.db")
cursor = connection.cursor()

cursor.execute("""
INSERT INTO water_level
(level, motor_status, tank_status, date, time)
VALUES
(80, 'OFF', 'NORMAL', '21-07-2026', '10:00 AM')
""")

connection.commit()
connection.close()

print("Data inserted successfully!")
 