import sqlite3

connection = sqlite3.connect("water_tank.db")
cursor = connection.cursor()

cursor.execute("SELECT * FROM water_level")

rows = cursor.fetchall()

for row in rows:
    print(row)

connection.close()