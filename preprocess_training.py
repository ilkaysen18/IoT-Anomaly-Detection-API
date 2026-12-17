# Import libraries:
import os
import pickle
import kagglehub
import pandas as pd
from sklearn.ensemble import IsolationForest
from sklearn.metrics import classification_report, confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# Ensures that an artifacts directtory exists for Model Storage:
os.makedirs("artifacts", exist_ok=True)


# =====================================================================
#    1.    DATA INGESTION  (Kreuzberger et al., 2023):
# =====================================================================

print("Downloading dataset via kagglehub...")
dataset_path = kagglehub.dataset_download(
	"dnkumars/industrial-equipment-monitoring-dataset"
)
csv_files = [f for f in os.listdir(dataset_path) if f.lower().endswith(".csv")]
raw_df = pd.read_csv(os.path.join(dataset_path, csv_files[0]))
print(f"Raw dataset loaded: {len(raw_df)} rows")


# =====================================================================
#    2.    DATA PROCESSING:  PREPROCESSIING  (Mumuni & Mumuni, 2024):
# =====================================================================

# This structures/connects raw Kaggle columns to the wind turbine domain schema:
schema_structure = {
	"temperature": "temperature",
	"humidity": "humidity",
	"vibration": "sound_volume", # Acoustic/Vibration proxy
	"faulty": "is_anomaly",
}
df = raw_df[list(schema_structure.keys())].rename(columns=schema_structure)
df = df.drop_duplicates().dropna(
	subset=["temperature", "humidity", "sound_volume"]
)
df = df[(df["humidity"].between(0, 100)) & (df["sound_volume"] >= 0)]


# =====================================================================
#    3.    DATA HANDLING:  TRAIN/TEST SPLIT  (Sculley et al., 2015):
# =====================================================================

# For the features/variables:
FEATURES = ["temperature", "humidity", "sound_volume"]
X = df[FEATURES]
y = df["is_anomaly"]

# Split BEFORE scaling – to prevent data leakage:
X_train, X_test, y_train, y_test = train_test_split(
	X, y, test_size=0.20, random_state=42, stratify=y
)

# Save stored testing set fır simulated real-time (JSON) streaming:
stream_df = X_test.copy()
stream_df["ground_truth"] = y_test.values
stream_df.to_csv("artifacts/testing_stream.csv", index=False)


# =====================================================================
#    4.    DATA PROCESSING:  FEATURE ENGINEERING & MODEL TRAINING  (Koukaras & Tjortjis, 2025):
# =====================================================================

# Scaling/Standardizing the training & testing sets:
scaler = StandardScaler()
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

# Contamination Rate = anomaly/defect/fault rate in IsolationForest.
# Trains Isolation Forest using the training set's anomaly proportion:
contamination_rate = float(y_train.mean())
model = IsolationForest(
	n_estimators=100, contamination=contamination_rate, random_state=42
)
model.fit(X_train_scaled)


# =====================================================================
#    5.    OFFLINE MODEL VALIDATION:
# =====================================================================

# tn = True Negative, fp = False Positive, fn = False Negative, tp = True Positive
#	for the (Binary Classification) Confusion Matrix.

# ----------------------------------------------------------------------------
# Interpretation of Model Prediction Results:
# ----------------------------------------------------------------------------
# tn = machine component for the wind turbine was normal (0),
# 	The model correctly predicted the result as normal (0). No Alert necessary.
# ----------------------------------------------------------------------------
# fp = the component was normal (0),
# 	The model mispredicted it as an anomaly (1). False Alert.
# ----------------------------------------------------------------------------
# fn = the component was faulty (1),
# 	The model mispredicted it as normal (0). Missed Alert (Anomaly).
# ----------------------------------------------------------------------------
# tp = the component was faulty (1),
# 	The model correctly predicted it as an anomaly (1). Valid Alert.
# ----------------------------------------------------------------------------

# However, IsolationForest outputs:
# 	-1 = anomaly.
# 	1 = normal (i.e. no anomaly).

# Thus, the results must be scaled/standardized:
raw_preds = model.predict(X_test_scaled)
y_pred = [1 if p == -1 else 0 for p in raw_preds]

# .ravel() flattens the 2x2 grid of the Confusion Matrix into a simple list of values:
tn, fp, fn, tp = confusion_matrix(y_test, y_pred).ravel()

# Finally, the results are printed/outputted:
print("\n=== Offline Validation: Confusion Matrix ===")
print(f"True Negatives (TN = Valid Normal Results):			{tn}")
print(f"False Positives (FP = False Alerts):				{fp}")
print(f"False Negatives (FN = Missed Alerts/Anomalies):		{fn}")
print(f"True Positives (TP = Anomolies Correctly Alerted):	{tp}\n")
print("=== Classification Report ===")
print(classification_report(y_test, y_pred))


# =====================================================================
#    6.    SERIALIZE ARTIFACTS TO MODEL STORAGE  (.pkl):
# =====================================================================

with open("artifacts/scaler.pkl", "wb") as f:
	pickle.dump(scaler, f)

with open("artifacts/anomaly_model.pkl", "wb") as f:
	pickle.dump(model, f)

print("Success! Saved the following artifacts to artifacts/:")
print(" – artifacts/scaler.pkl")
print(" – artifacts/anomaly_model.pkl")
print(f" – artifacts/testing_stream.csv ({len(stream_df)} streaming records)")


# End of this file.
