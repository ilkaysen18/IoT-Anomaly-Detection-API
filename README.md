# IoT Anomaly Detection API
###### Project: From Model to Production
###### *Anomaly detection in an IoT setting using stream processing*

<br>

#### Goals
The main goal of this project is to develop an anomaly detection system, which integrates with the production environment/system of a factory that produces machine components for wind turbines.


#### Conceptual Architecture of the System

<img width="596" height="365" alt="image" src="https://github.com/user-attachments/assets/bff25d77-b04c-418f-991b-0f1bcd5d2723" />

#### Structure / Quick Navigation
- [.gitignore](.gitignore) – This is an auto-generated Python template, which ignores: environment, cache, & runtime files.
- [requirements.txt](requirements.txt) – This lists the Python dependencies.
- [preprocess_training.py](preprocess_training.py) – Offline Pipeline: ingestion (Kaggle), splitting training & testing sets.
- [app.py](app.py) – Production Service: Flask RESTful API (POST /predict & GET /health)
- [stream_simulator.py](stream_simulator.py) – Real-time stream simulator: sends testing stream (CSV) as JSON to Flask.
- [artifacts/](artifacts/) – This includes: the stored trained model, & the testing stream for reproducibility.
  - [anomaly_model.pkl](artifacts/anomaly_model.pkl) – Trained anomaly detection model.
  - [testing_sensor_stream.csv](artifacts/testing_sensor_stream.csv) – Testing set for simulated JSON stream.
  - [scaler.pkl](artifacts/scaler.pkl) – StandardScaler prevents data skew when serving the training set.
