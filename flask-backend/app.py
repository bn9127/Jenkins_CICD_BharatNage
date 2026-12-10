import os
import json
import socket
from datetime import datetime
from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

DATA_FILE = os.path.join(os.path.dirname(__file__), "submissions.json")

def load_submissions():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []
    return []

def save_submissions(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "flask-backend",
        "version": "1.2.0-cicd",
        "hostname": socket.gethostname(),
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }), 200

@app.route("/api", methods=["GET"])
def api_status():
    return jsonify({
        "message": "Flask Backend deployed automatically via Jenkins CI/CD",
        "served_by": socket.gethostname()
    }), 200

@app.route("/submit", methods=["POST"])
def submit():
    payload = request.get_json(silent=True) or request.form.to_dict()
    name = payload.get("name", "").strip()
    email = payload.get("email", "").strip()
    role = payload.get("role", "DevOps Engineer").strip()

    if not name or not email:
        return jsonify({"error": "Name and email are required"}), 400

    submissions = load_submissions()
    entry = {
        "id": len(submissions) + 1,
        "name": name,
        "email": email,
        "role": role,
        "deployed_via": "Jenkins CI/CD Pipeline",
        "created_at": datetime.utcnow().isoformat() + "Z"
    }
    submissions.append(entry)
    save_submissions(submissions)

    return jsonify({
        "status": "success",
        "message": f"Submission recorded for {name}",
        "data": entry
    }), 201

@app.route("/api/submissions", methods=["GET"])
def get_submissions():
    submissions = load_submissions()
    return jsonify({
        "count": len(submissions),
        "submissions": submissions
    }), 200

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
