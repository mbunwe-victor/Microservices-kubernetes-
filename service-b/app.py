import os

import redis
from flask import Flask, jsonify

app = Flask(__name__)

REDIS_HOST = os.getenv("REDIS_HOST", "redis")
REDIS_PORT = int(os.getenv("REDIS_PORT", "6379"))
REDIS_DB = int(os.getenv("REDIS_DB", "0"))
COUNTER_KEY = os.getenv("COUNTER_KEY", "pong_counter")


def get_redis_client():
    return redis.Redis(
        host=REDIS_HOST, port=REDIS_PORT, db=REDIS_DB, decode_responses=True
    )


@app.get("/pong")
def pong():
    client = get_redis_client()
    count = client.incr(COUNTER_KEY)
    return jsonify({"service": "service-b", "message": "pong", "counter": count})


@app.get("/health")
def health():
    return jsonify({"status": "ok", "service": "service-b"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
