from web.attack_manager import (
    start_cpu_attack,
    start_memory_attack,
    start_access_attack,
    stop_all_attacks
)
from flask import Flask, jsonify, render_template
from web.shared_state import shared_data

app = Flask(__name__)

@app.route("/")
def dashboard():
    return render_template("dashboard.html")

@app.route("/api/metrics")
def metrics():
    return jsonify({
        "cpu": shared_data["cpu"],
        "memory": shared_data["memory"]
    })

@app.route("/api/alerts")
def alerts():
    return jsonify(shared_data["alerts"])

@app.route("/api/logs")
def logs():
    return jsonify(shared_data["logs"])

@app.route("/api/attack/cpu", methods=["POST"])
def cpu_attack():
    return {"message": start_cpu_attack()}

@app.route("/api/attack/memory", methods=["POST"])
def memory_attack():
    return {"message": start_memory_attack()}

@app.route("/api/attack/access", methods=["POST"])
def access_attack():
    return {"message": start_access_attack()}

@app.route("/api/attack/stop", methods=["POST"])
def stop_attacks():
    return {"message": stop_all_attacks()}

if __name__ == "__main__":
    app.run(debug=True)
