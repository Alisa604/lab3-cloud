from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/info")
def info():
    return jsonify({"message": "Hello from Service 2", "version": "1.0"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5002)
