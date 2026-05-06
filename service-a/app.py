import os

import requests
from flask import Flask, jsonify

app = Flask(__name__)

SERVICE_B_URL = os.getenv("SERVICE_B_URL", "http://service-b:5001/pong")


@app.get("/ping")
def ping():
    try:
        response = requests.get(SERVICE_B_URL, timeout=5)
        response.raise_for_status()
        payload = response.json()
        return jsonify(
            {
                "service": "service-a",
                "message": "ping -> pong",
                "service_b_response": payload,
            }
        )
    except requests.RequestException as exc:
        return jsonify({"service": "service-a", "error": str(exc)}), 502


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "service-a"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
