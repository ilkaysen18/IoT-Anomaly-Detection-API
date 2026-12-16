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
