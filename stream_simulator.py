# Imports required libraries:
import time
import pandas as pd
import requests


# Sets the following:
#    The target Flask API/URL,
#    The path to the Testing file (CSV),
#    The time between each simulated sensor reading.
API_URL = "http://127.0.0.1:5000/predict"
STREAM_FILE = "artifacts/testing_stream.csv"
INTERVAL_SECONDS = 1.5


# Defines and runs the following function:
def run_stream():
    df = pd.read_csv(STREAM_FILE)
    print(
        f"Starting IoT sensor stream ({len(df)} records) -> {API_URL}\n"
        + "-" * 70
    )

    for idx, row in df.iterrows():
        payload = {
            "item_id": f"WT-COMP-{1000 + idx}",
            "temperature": round(float(row["temperature"]), 2),
            "humidity": round(float(row["humidity"]), 2),
            "sound_volume": round(float(row["sound_volume"]), 2),
        }
        
        try:
            response = requests.post(API_URL, json=payload, timeout=5)
            result = response.json()
            print(
                f"[{payload['item_id']}] Input: {payload['temperature']}℃, "
                f"{payload['humidity']}% {payload['sound_volume']}dB --> "
                f"Score: {result['anomaly_score']} | Alert:"
                f" {result['alert_level'].upper()} "
                f"(Actual: {int(row['ground_truth'])}) [{result['latency_ms']}ms]"
            )
        except requests.exceptions.RequestException as e:
            print(f"Connection Error: {e}. Ensure app.py is running.")
            break
            
        time.sleep(INTERVAL_SECONDS)

if __name__ == "__main__":
    run_stream()


# End of this file.
