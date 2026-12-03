from flask import Flask, render_template, request, redirect
import sqlite3

from route_optimizer import optimize_route

app = Flask(__name__)

DATABASE = "database.db"


# Home Page
@app.route("/")
def home():
    return render_template("index.html")


# Emergency Report Page
@app.route("/report")
def report():
    return render_template("report.html")


# Submit Emergency
@app.route("/submit-emergency", methods=["POST"])
def submit_emergency():

    # Get location
    location = request.form["location"]
    latitude = request.form["latitude"]
    longitude = request.form["longitude"]

    # Get emergency details
    emergency_type = request.form["type"]
    severity = request.form["severity"]
    description = request.form["description"]

    # Find best route
    best_route = optimize_route(emergency_type, severity)

    # Connect to database
    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    # Save emergency into database
    cursor.execute("""
        INSERT INTO emergencies
        (
            location,
            latitude,
            longitude,
            emergency_type,
            severity,
            description,
            traffic,
            eta,
            risk,
            route,
            route_score
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        location,
        latitude,
        longitude,
        emergency_type,
        severity,
        description,
        best_route["traffic"],
        best_route["eta"],
        best_route["risk"],
        best_route["route"],
        best_route["score"]
    ))

    connection.commit()

    emergency_id = cursor.lastrowid

    connection.close()

    # Show result page
    return render_template(
        "result.html",
        emergency_id=emergency_id,
        location=location,
        emergency_type=emergency_type,
        severity=severity,
        route=best_route["route"],
        traffic=best_route["traffic"],
        eta=best_route["eta"],
        risk=best_route["risk"],
        score=best_route["score"]
    )


# Vehicle Data
@app.route("/vehicles")
def vehicles():

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM vehicles
        ORDER BY id
    """)

    vehicles = cursor.fetchall()

    connection.close()

    return {
        "vehicles": [
            {
                "id": vehicle["id"],
                "vehicle_number": vehicle["vehicle_number"],
                "vehicle_type": vehicle["vehicle_type"],
                "latitude": vehicle["latitude"],
                "longitude": vehicle["longitude"],
                "status": vehicle["status"],
                "emergency_id": vehicle["emergency_id"]
            }
            for vehicle in vehicles
        ]
    }


# Control Room Dashboard
@app.route("/dashboard")
def dashboard():

    connection = sqlite3.connect(DATABASE)
    connection.row_factory = sqlite3.Row

    cursor = connection.cursor()

    cursor.execute("""
        SELECT * FROM emergencies
        ORDER BY id DESC
    """)

    emergencies = cursor.fetchall()

    connection.close()

    return render_template(
        "dashboard.html",
        emergencies=emergencies
    )


# Update Emergency Status
@app.route("/update-status/<int:emergency_id>", methods=["POST"])
def update_status(emergency_id):

    status = request.form["status"]

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        UPDATE emergencies
        SET status = ?
        WHERE id = ?
    """, (status, emergency_id))

    connection.commit()
    connection.close()

    return redirect("/dashboard")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)