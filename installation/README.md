# Installation & Run Instructions


### 1. Clone the repository:
###### bash:
git clone https://github.com/<ilkaysen18>/<IoT-Anomaly-Detection-API>.git
cd <IoT-Anomaly-Detection-API>


### 2. Create & activate a virtual environment:
Optional recommendation:
###### bash:
python -m venv .venv
###### For Windows:
.venv\Scripts\activate
###### macOS / Linux:
source .venv/bin/activate


### 3. Install dependencies:
###### bash:
pip install -r requirements.txt


### 4. Preprocess data & train the model – for the Offline Training Pipeline:
Trained model (.pkl) artifacts & testing_stream.csv are included in artifacts/ for API testing.

You may run the following  to reproduce it:
###### bash:
python preprocess_training.py 


