from pathlib import Path
import random

import joblib
import numpy as np
from flask import Flask, jsonify, render_template, request

from blockchain.web3_service import StreetLightBlockchain


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "fault_model.pkl"

app = Flask(__name__, template_folder="frontend", static_folder="frontend/static")

# Load trained model
model = joblib.load(MODEL_PATH)
blockchain_service = StreetLightBlockchain(base_dir=BASE_DIR)


def generate_sensor_data():
    """Generate sensor data using healthy and faulty patterns from the training set."""
    is_fault = random.random() < 0.4

    if is_fault:
        sample = {
            "pole_id": f"Pole {random.randint(1, 30)}",
            "voltage": random.randint(160, 180),
            "current": round(random.uniform(0.18, 0.6), 2),
            "temperature": random.randint(65, 88),
            "brightness": random.randint(5, 35),
            "sample_type": "fault",
        }
    else:
        sample = {
            "pole_id": f"Pole {random.randint(1, 30)}",
            "voltage": random.randint(205, 230),
            "current": round(random.uniform(0.85, 1.3), 2),
            "temperature": random.randint(30, 50),
            "brightness": random.randint(75, 95),
            "sample_type": "healthy",
        }

    sample["energy"] = round(sample["voltage"] * sample["current"], 2)
    return sample


def predict_sample(sample):
    """Predict fault status for a sensor sample."""
    features = np.array([[
        sample["voltage"],
        sample["current"],
        sample["temperature"],
        sample["brightness"],
    ]])

    prediction = model.predict(features)
    return "Fault" if int(prediction[0]) == 1 else "Healthy"


def log_prediction_to_blockchain(sample, prediction, repair_log=None):
    """Record the prediction in blockchain or local fallback storage."""
    sample.setdefault("pole_id", f"Pole {random.randint(1, 30)}")

    if repair_log is None:
        repair_log = "Maintenance required" if prediction == "Fault" else "No repair needed"

    return blockchain_service.record_status(
        pole_id=sample["pole_id"],
        status=prediction,
        repair_log=repair_log,
    )


@app.route("/")
def home():
    return render_template("dashboard.html")


@app.route("/generate-data", methods=["GET"])
def generate_data():
    return jsonify(generate_sensor_data())


@app.route("/predict", methods=["POST"])
def predict():
    sample = request.get_json(silent=True) or {}

    required_fields = ["voltage", "current", "temperature", "brightness"]
    if not all(field in sample for field in required_fields):
        return jsonify({"error": "Missing required sensor fields"}), 400

    prediction = predict_sample(sample)
    blockchain_result = log_prediction_to_blockchain(sample, prediction)

    return jsonify({
        "prediction": prediction,
        "blockchain": blockchain_result,
    })


@app.route("/api/live-update", methods=["GET"])
def live_update():
    sample = generate_sensor_data()
    prediction = predict_sample(sample)
    blockchain_result = log_prediction_to_blockchain(sample, prediction)

    return jsonify({
        "sample": sample,
        "prediction": prediction,
        "energy": sample["energy"],
        "blockchain": blockchain_result,
        "blockchain_logs": blockchain_service.get_recent_logs(limit=8),
        "system_status": blockchain_service.get_status_summary(),
    })


@app.route("/blockchain-logs", methods=["GET"])
def blockchain_logs():
    return jsonify({"logs": blockchain_service.get_recent_logs(limit=12)})


@app.route("/maintenance", methods=["POST"])
def maintenance():
    data = request.get_json(silent=True) or {}
    pole_id = data.get("pole_id")
    repair_log = data.get("repair_log", "Maintenance updated")

    if not pole_id:
        return jsonify({"error": "pole_id is required"}), 400

    blockchain_result = blockchain_service.record_status(
        pole_id=pole_id,
        status="Maintenance Updated",
        repair_log=repair_log,
    )

    return jsonify({
        "message": "Maintenance log stored",
        "blockchain": blockchain_result,
        "blockchain_logs": blockchain_service.get_recent_logs(limit=8),
    })


@app.route("/system-status", methods=["GET"])
def system_status():
    return jsonify(blockchain_service.get_status_summary())


if __name__ == "__main__":
    app.run(debug=True)