import random
from flask import Flask, jsonify

app = Flask(__name__)

QUOTES = [
    {"quote": "Simplicity is the soul of efficiency.", "author": "Austin Freeman"},
    {"quote": "First, solve the problem. Then, write the code.", "author": "John Johnson"},
    {"quote": "Make it work, make it right, make it fast.", "author": "Kent Beck"}
]

@app.route("/health")
def health():
    return jsonify({"status": "ok"})

@app.route("/quote")
def quote():
    return jsonify(random.choice(QUOTES))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
