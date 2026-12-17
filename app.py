# Imports libraries:
import logging
import pickle
import time
from flask import Flask, jsonify, request
import numpy as np


# Creates main Flask web app and uses __name__ to locate files:
app = Flask(__name__)


# Configures Monitoring & Logging (Ops):
logging.basicConfig(
    filename="artifacts/api_monitoring.log",
	level=logging.INFO,
	format="%(asctime)s | %(levelname)s | %(message)s",
)


# Loads serialized artifacts from Model Storage – once at startup:

with open("artifacts/scaler.pkl", "rb") as f:
    scaler = pickle.load(f)
# rb = read binary.

with open ("artifacts/anomaly_model.pkl", "rb") as f:
    model = pickle.load(f)


# Defines the Alert Status/System:
def get_alert_status(score: float) -> str:
    """Connects IsolationForest decision_function score to Alert levels (Ops)."""
    if score < -0.05:
        return "hot" # Critical Anomaly -> Triggers end-user DSS Alert.
    elif score < 0.05:
        return "warm" # Borderline Drift -> Early warning indicator.
    return "cold" # Normal range – No Anomaly.


# Creates a URL to check the status (health).
# Confirms Flask server is running/ready,
# Without the need to send the sensor data:
@app.route("/health", methods=["GET"])
def health():
    """Diagnostic endpoint verifies API availability and/or model is ready."""
    return jsonify({"status": "online", "model": "IsolationForest-v1"}), 200


# Binds URL path and HTTP method (e.g. POST /predict) to the Python function.
# So Flask can execute the relevant code for client requests:
@app.route("/predict", methods=["POST"])
def predict():
    """Real-time inference endpoint accepts continuous JSON sensor data."""
    start_time = time.time()
    payload = request.get_json(silent=True)

    # 1.    Validates incoming JSON schema:
    required_fields = ["temperature", "humidity", "sound_volume"]
    if not payload or not all(field in payload for field in required_fields):
        logging.warning(f"400 Bad Request | Invalid Schema: {payload}")
        return (
            jsonify({"error": f"Required JSON Keys: {required_fields}"}),
            400,
        )
    
    try:
        # 2.    Extracts and scales features/variables using the saved Training scaler:
        raw_features = np.array([[
            float(payload["temperature"]),
            float(payload["humidity"]),
            float(payload["sound_volume"]),
        ]])
        scaled_features = scaler.transform(raw_features)

        # 3.    Computes Anomaly Score, where lower values = stronger Anomaly:
        score = float(model.decision_function(scaled_features)[0])
        alert_level = get_alert_status(score)
        latency_ms = round((time.time() - start_time) * 1000, 2)
        # Where ms = milliseconds (in response latency).
        
        # Response Latency is the interval between sending a request and receiving a response;
        # measured in milliseconds.
        
        # 4.    Logs prediction & response latency for Monitoring (Ops):
        logging.info(
            f"item_id={payload.get('item_id', 'N/A')} | score={score:.4f} | "
            f"status={alert_level} | latency={latency_ms}ms"
        )

        return (
            jsonify({
                "item_id": payload.get("item_id", "N/A"),
                "anomaly_score": round(score, 4),
                "alert_level": alert_level,
                "is_anomaly": alert_level == "hot",
                "latency_ms": latency_ms,
            }),
            200,
        )

    except (ValueError, TypeError):
        logging.error(f"400 Bad Request | Non-numeric sensor value: {payload}")
        return jsonify({"error": "Sensor data must be numeric"}), 400


# Starts Flask web server on port 5000, when running the file:
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)


# End of this file.
