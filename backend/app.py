# Simple backend API written in Python Flask
import logging
import os
import socket

from flask import Flask, jsonify
from prometheus_client import Counter, generate_latest

# Settings come from environment variables (set by Docker / Kubernetes)
APP_ENV = os.getenv("APP_ENV", "local")
APP_VERSION = os.getenv("APP_VERSION", "dev")

# Logging: write every log line to the console AND to a file
os.makedirs("/var/log/app", exist_ok=True)
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s env=" + APP_ENV + " %(message)s",
    handlers=[
        logging.StreamHandler(),                     # console (kubectl logs)
        logging.FileHandler("/var/log/app/app.log"),  # log file
    ],
)

# Metric: count how many requests each page gets
REQUESTS = Counter("app_requests_total", "Total requests", ["page"])

app = Flask(__name__)


@app.route("/api/hello")
def hello():
    REQUESTS.labels("hello").inc()
    logging.info("hello page called")
    return jsonify(
        message="Hello from the backend - version 2",
        env=APP_ENV,
        version=APP_VERSION,
        pod=socket.gethostname(),
    )


@app.route("/health")
def health():
    return jsonify(status="ok")


@app.route("/metrics")
def metrics():
    return generate_latest()
