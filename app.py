from flask import Flask, render_template, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/api/status")
def status():
    return jsonify({
        "jobs": 5,
        "cloud_nodes": 3,
        "status": "Running"
    })

if __name__ == "__main__":
    app.run(debug=True)
    