from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = [
    {"id": 1, "name": "Learn DevOps", "status": "In Progress"},
    {"id": 2, "name": "Build Docker Image", "status": "Pending"}
]


@app.route("/")
def home():
    return jsonify({
        "application": "DevOps Demo Application",
        "version": "1.0",
        "status": "running"
    })


@app.route("/health")
def health():
    return jsonify({
        "status": "UP"
    })


@app.route("/tasks", methods=["GET"])
def get_tasks():
    return jsonify(tasks)


@app.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json()

    task = {
        "id": len(tasks) + 1,
        "name": data["name"],
        "status": "Pending"
    }

    tasks.append(task)

    return jsonify(task), 201


@app.route("/version")
def version():
    return jsonify({
        "version": "1.0"
    })


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)