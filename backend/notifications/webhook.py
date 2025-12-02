from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/webhook/task-updated', methods=['POST'])
def task_updated_webhook():
    data = request.json
    print(f"Task updated webhook: {data}")
    return jsonify({"status": "received"})

@app.route('/webhook/task-completed', methods=['POST'])
def task_completed_webhook():
    data = request.json
    print(f"Task completed: {data['task_name']}")
    return jsonify({"status": "processed"})

@app.route('/webhook/user-login', methods=['POST'])
def user_login_webhook():
    data = request.json
    print(f"User login: {data['user_id']}")
    return jsonify({"status": "logged"})
