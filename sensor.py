import sqlite3
import random
import time
from datetime import datetime

water_level = random.randint(0, 100)

water_level = random.randint(0, 100)

if water_level >= 90:
    tank_status = "FULL"

elif water_level >= 30:
    tank_status = "NORMAL"

else:
    tank_status = "LOW"

if water_level < 20:
    motor_status = "ON"
else:
    motor_status = "OFF"

print("Water Level:", water_level, "%")
print("Tank Status:", tank_status)
print("Motor Status:", motor_status)

now = datetime.now()

current_date = now.strftime("%d-%m-%Y")
current_time = now.strftime("%I:%M:%S %p")

connection = sqlite3.connect("water_tank.db")
cursor = connection.cursor()

cursor.execute("""
INSERT INTO water_level
(level, motor_status, tank_status, date, time)
VALUES (?, ?, ?, ?, ?)
""", (
    water_level,
    motor_status,
    tank_status,
    current_date,
    current_time
))

connection.commit()
connection.close()

print("Sensor data saved successfully!")

