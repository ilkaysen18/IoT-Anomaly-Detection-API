# Installation & Run Instructions

<br>

### *First, INSTALL & SET UP the Program:*

<br>

### 1. Clone the repository:
#### ``` bash: ```
``` git clone https://github.com/ilkaysen18/IoT-Anomaly-Detection-API ```

``` cd IoT-Anomaly-Detection-API ```

<br>

### 2. Create & activate a virtual environment:
Optional recommendation:
``` #### bash: ```
``` python -m venv .venv ```
``` #### For Windows: ```
``` .venv\Scripts\activate ```
``` #### For macOS / Linux: ```
``` source .venv/bin/activate ```

<br>

### 3. Install dependencies:
``` #### bash: ```
``` pip install -r requirements.txt ```

<br>

### _Next, RUN the Program on Python:_

<br>

### 4. Preprocess data & train the model – for the Offline Training Pipeline:
Trained model (.pkl) artifacts & testing_stream.csv are included in artifacts/ for API testing.

You may run the following  to reproduce it:
#### ``` bash: ```
``` python preprocess_training.py ```

<br>

### 5. Start the Flask RESTful API – in Terminal 1:
Launch production inference on:
``` http://127.0.0.1:5000 ```
#### ``` bash: ```
``` python app.py ```

<br>

### 6. Verify the service on your browser or Postman:
Verify health check with the following:
``` GET ```
``` http://127.0.0.1:5000/health ```

<br>

### 7. Run the real-time Stream Simulator – in Terminal 2:
To stream live testing records/data through JSON:
``` #### bash: ```
``` python stream_simulator.py ```

<br>

### *Last of all, TEST the Data on Postman:*

<br>

### 8. POST /predict:
#### Method & URL: 
``` POST ```
``` http://127.0.0.1:5000/predict ```
#### Header/s:
``` Content-Type: ```
``` application/json ```
#### Request Example using JSON:
``` { ```
```  "item_id": "WT-COMP-1042", ```
```  "temperature": 84.5, ```
```  "humidity": 68.2, ```
```  "sound_volume": 92.1 ```
``` } ```

<br>

### *Installation & Run is Complete.*
