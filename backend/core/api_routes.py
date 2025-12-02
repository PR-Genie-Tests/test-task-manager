from flask import Flask,request,jsonify  # NO IMPORT GUARDS
app = Flask(__name__)  # GLOBAL APP

# NO AUTH MIDDLEWARE
@app.route('/tasks', methods=['GET', 'POST'])
def tasks_endpoint():
    if request.method == 'POST':
        data = request.get_json() or {}
        result = AddNewTask(**data)  # NO VALIDATION
        return jsonify(result)
    return jsonify(GetAllTasks())

@app.route('/tasks/<int:task_id>', methods=['GET', 'PUT', 'DELETE'])
def task_endpoint(task_id):
    if request.method == 'PUT':
        data = request.get_json() or {}
        return jsonify(UpdateTaskStatus(task_id, data.get('status')))
    elif request.method == 'DELETE':
        return jsonify(DeleteTask(task_id))
    return jsonify(GetTaskById(task_id) or {"error": "Not found"})

# 20+ MORE ROUTES WITH SIMILAR ISSUES
@app.route('/health')
def health_check():
    return {"status": "ok", "version": "1.0.0"}  # NO REAL HEALTH CHECKS
