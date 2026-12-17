# Installation & Run Instructions

<br>

### *First, INSTALL & SET UP the Program:*

<br>

### 1. Download the GitHub repository
Copy and paste the GitHub link in your browser:

``` https://github.com/ilkaysen18/IoT-Anomaly-Detection-API ``` 

Click: Code > Download ZIP

Once downloaded, extract the *main* folder from the *ZIP* file.

<br>

### 2. Open a System/Code Terminal on your device (e.g. Command Prompt, PowerShell)
Type/Paste this in the terminal prompt:

``` cd ```

Followed by dragging and dropping the downloaded & extracted *main* file.

The prompt should look like this:

``` cd C:\Users\ilkay\Downloads\IoT-Anomaly-Detection-API-main ```

(with your own file location details of course!)

Now hit enter.

<br>

### 3. Create & activate a virtual environment
*Optional recommendation*

***.venv*** creates a hidden folder that stores an isolated Python *virtual environment*.

It's purpose is to keep the project's packages and dependencies separate from a device's global Python setup.

Type:

``` python -m venv .venv ```

###### For Windows:

``` .venv\Scripts\activate ```

###### For macOS / Linux:

``` source .venv/bin/activate ```

<br>

### 4. Install dependencies:
Type/Paste: 

``` pip install -r requirements.txt ```

<br>

### _Next, RUN the Program on Python:_

<br>

### 5. Preprocess data & train the model – for the Offline Training Pipeline:
Trained model (.pkl) artifacts & testing_stream.csv are included in artifacts/ for API testing.

You may run the following to reproduce it.

Type/Paste: 

``` python preprocess_training.py ```

<br>

### 6. Start the Flask RESTful API:
( You will launch the production inference on: *http://127.0.0.1:5000* )

**So first of all, type/paste this:**

``` python app.py ```

Next, leave Terminal 1 open – do not close it or type anything else.

Open a second Terminal tab/window – Terminal 2.

(The 2 separate Terminal tabs/windows are because *app.py* (the Flask server), and *stream_simulator.py* (the sensor stream), will be running at the same time.

So keep both tabs/windows open.

<br>

### 7. Verify the service on your browser or Postman:
Verify health check with the following.

###### Type this into a Web Browser:

``` http://127.0.0.1:5000/health ```

###### Or, type/paste this in Postman: 

``` GET ```

``` http://127.0.0.1:5000/health ```

<br>

### 8. Run the real-time Stream Simulator – in Terminal 2:
To stream the live Testing records/data (JSON), type/paste these prompts into Terminal 2: 

- Repeat Steps 2–3:
  ###### Step 2:
    ``` cd C:\Users\ilkay\Downloads\IoT-Anomaly-Detection-API-main ```

    (with your own file location details of course!)

    Hit enter.
  ###### Step 3: 
    ``` python -m venv .venv ```

    ###### For Windows:
    ``` .venv\Scripts\activate ```

    ###### For macOS / Linux:
    ``` source .venv/bin/activate ```
- Followed by:

    ``` python stream_simulator.py ```

<br>

### *Last of all, TEST the Data on Postman:*

<br>

### 9. POST /predict:

First of all, keep the Terminals running.

Next, in the Postman Desktop App (which is available at: *https://www.postman.com*),

Open a new tab in the Postman Desktop App.

- Type/Paste the following in the Request URL bar / URL field:
  ``` http://127.0.0.1:5000/predict ```
- Set the Method to:
  ``` POST ```
- Click: *Headers* > under *Key*, type/select: Content-Type > for *Value*, type/select: application/json.
- Click: *Body* > select *raw* for Radio button > and *JSON* for the dropdown.
- Paste the following Test Payload in the text editor box:
  
  ``` { ```
  
  ```  "item_id": "WT-COMP-1042", ```

  ```  "temperature": 84.5, ```

  ```  "humidity": 68.2, ```

  ```  "sound_volume": 92.1 ```

  ``` } ```
- Lastly, click to *Send* the request.

<br>

### *Installation & Run is Complete.*
