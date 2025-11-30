from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

SERVICE1_URL = "http://localhost:5001"
SERVICE2_URL = "http://localhost:5002"


@app.route("/")
def home():
    return "Hello from Proxy — AWS Cloud Migration"


@app.route("/service1")
def call_service1():
    r = requests.get(f"{SERVICE1_URL}/data")
    return jsonify({"service1_response": r.json()})


@app.route("/service2")
def call_service2():
    r = requests.get(f"{SERVICE2_URL}/info")
    return jsonify({"service2_response": r.json()})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
