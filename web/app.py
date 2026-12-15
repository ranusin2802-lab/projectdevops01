import os
import requests
from flask import Flask, render_template_string

app = Flask(__name__)

# Read the API URL from an environment variable
QUOTES_URL = os.getenv("QUOTES_URL", "http://quotes-api:5000/quote")

HTML = """
<!DOCTYPE html>
<html>
<body style="font-family: Arial; text-align: center; margin-top: 80px;">
    {% if error %}
        <p style="color: red;">{{ error }}</p>
    {% else %}
        <h2>"{{ quote }}"</h2>
        <p>— <strong>{{ author }}</strong></p>
    {% endif %}
    <button onclick="window.location.reload()">New Quote</button>
</body>
</html>
"""

@app.route("/")
def index():
    try:
        res = requests.get(QUOTES_URL, timeout=3)
        data = res.json()
        return render_template_string(HTML, quote=data["quote"], author=data["author"])
    except Exception as e:
        return render_template_string(HTML, error=f"Error: {e}")

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000)
