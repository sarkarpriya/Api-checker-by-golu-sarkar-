from flask import Flask, render_template, request, jsonify
import requests
import time

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/check", methods=["POST"])
def check_api():
    data = request.json
    url = data.get("url")

    if not url:
        return jsonify({"status": "error", "message": "No URL provided"}), 400

    try:
        start = time.time()
        response = requests.get(url, timeout=8)
        end = time.time()

        return jsonify({
            "status": "alive" if response.status_code < 500 else "error",
            "http_code": response.status_code,
            "response_time": f"{int((end - start) * 1000)} ms"
        })

    except requests.exceptions.RequestException:
        return jsonify({
            "status": "dead",
            "http_code": "N/A",
            "response_time": "N/A"
        })

if __name__ == "__main__":
    app.run(debug=True)
