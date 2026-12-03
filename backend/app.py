
from flask import Flask, jsonify
from flask_cors import CORS
from database import get_all_vehicles

app = Flask(__name__)
CORS(app)


@app.route("/")
def home():
    return jsonify({
        "message": "Vehicle Analytics Backend Running"
    })


@app.route("/api/health")
def health():
    return jsonify({
        "status": "success",
        "message": "Backend is working",
        "detection": "YOLO",
        "tracking": "ByteTrack",
        "database": "PostgreSQL"
    })


@app.route("/api/vehicles")
def vehicles():

    records = get_all_vehicles()

    vehicle_list = []

    for record in records:
        vehicle_list.append({
            "id": record[0],
            "vehicle_id": record[1],
            "vehicle_type": record[2],
            "color": record[3],
            "timestamp": str(record[4]),
            "direction": record[5]
        })

    return jsonify({
        "total_vehicles": len(vehicle_list),
        "vehicles": vehicle_list
    })


@app.route("/api/vehicle-counts")
def vehicle_counts():

    records = get_all_vehicles()

    counts = {
        "Car": 0,
        "Motorcycle": 0,
        "Bus": 0,
        "Truck": 0
    }

    for record in records:
        vehicle_type = record[2]

        if vehicle_type in counts:
            counts[vehicle_type] += 1

    return jsonify({
        "total_vehicles": sum(counts.values()),
        "counts": counts
    })


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
