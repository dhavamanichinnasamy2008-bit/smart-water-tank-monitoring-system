from flask import Flask, render_template, request, redirect, url_for, session, send_file
import sqlite3
import csv

app = Flask(__name__)

app.secret_key = "smart_water_tank_project"

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        username = request.form["username"]
        password = request.form["password"]

        if username == "admin" and password == "admin123":
            session["logged_in"] = True
            return redirect(url_for("dashboard"))

        return render_template("login.html", error="Invalid Username or Password")

    return render_template("login.html", error="")

@app.route("/")
def home():
    return redirect(url_for("login"))

@app.route("/dashboard")
def dashboard():

    if "logged_in" not in session:
        return redirect(url_for("login"))

    # Connect to SQLite database
    connection = sqlite3.connect("water_tank.db")

    # Create a cursor
    cursor = connection.cursor()

    # Read the latest record
    cursor.execute("SELECT * FROM water_level ORDER BY id DESC LIMIT 1")

    # Store the result
    row = cursor.fetchone()

    cursor.execute("SELECT * FROM water_level ORDER BY id DESC LIMIT 10")
    history = cursor.fetchall()

    levels = []
    ids = []

    for record in reversed(history):
        ids.append(record[0])
        levels.append(record[1])

    level = row[1]

    if level >= 90:
       alert = "Tank Full"

    elif level >= 30:
       alert = "Water Level Normal"

    elif level >= 10:
       alert = "Low Water Level"

    else:
       alert = "Critical! Refill Immediately"

# Close the database
    connection.close()

    return render_template(
    "dashboard.html",
    data=row,
    alert=alert,
    history=history,
    ids=ids,
    levels=levels
    )

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/export")
def export_csv():

    # Connect to database
    connection = sqlite3.connect("water_tank.db")
    cursor = connection.cursor()

    # Read all records
    cursor.execute("SELECT * FROM water_level")
    rows = cursor.fetchall()

    # Create CSV file
    with open("water_level_history.csv", "w", newline="") as file:

        writer = csv.writer(file)

        # Header
        writer.writerow(["ID", "Water Level", "Motor Status", "Tank Status", "Date", "Time"])

        # Data
        writer.writerows(rows)

    connection.close()

    return send_file("water_level_history.csv", as_attachment=True)

if __name__ == "__main__":
    app.run(debug=True)