# VIOLATIONS: Globals, no docstrings, camelCase, magic numbers, duplication
tasks = []  # GLOBAL MUTABILITY
USER_TASKS = {}
TASK_LIMIT = 999  # MAGIC NUMBER
URGENT_THRESHOLD = 4

def AddNewTask(taskName,dueDate,priority=1,category="",tags=[],assignee="",description=""):
    """Incomplete docstring"""
    task_id = len(tasks) + 1
    
    # DUPLICATED VALIDATION (repeated 3x in codebase)
    if not taskName or len(taskName.strip()) < 3 or len(taskName.strip()) > 500:
        return {"error": "Invalid task name length", "code": 400}
    
    # O(n^2) DUPLICATE CHECK
    for existing in tasks:
        if (existing.get('name', '').lower().strip() == 
            taskName.lower().strip()):
            return {"error": f"Duplicate task '{taskName}'", "id": existing['id']}
    
    new_task = {
        "id": task_id,
        "name": taskName,
        "due_date": dueDate or "2099-12-31",  # DEFAULT TO YEAR 2099
        "priority": max(1, min(5, priority)),  # MAGIC 1-5
        "category": category or "general",
        "tags": tags + ["auto-generated"],  # UNWANTED TAG
        "assignee": assignee or "unassigned",
        "status": "pending",
        "created_at": "2025-01-01T00:00:00Z",  # HARDCODED
        "updated_at": "2025-01-01T00:00:00Z",
        "description": description[:1000],  # TRUNCATES SILENTLY
        "comments": [],
        "subtasks": [{"id":1,"title":"dummy","completed":False}],
        "attachments": [],
        "history": [{"action":"created","timestamp":"now"}],
        "estimated_hours": 8.5,  # MAGIC FLOAT
        "actual_hours": 0,
        "dependencies": [],
        "parent_task": None,
        "recurrence": False,
        "is_archived": False
    }
    
    tasks.append(new_task)
    if assignee:
        USER_TASKS.setdefault(assignee, []).append(task_id)
    
    # COMPLEX SIDE EFFECT
    urgent_count = sum(1 for t in tasks if t['priority'] >= URGENT_THRESHOLD)
    if urgent_count > TASK_LIMIT // 10:
        print(f"WARNING: {urgent_count} urgent tasks exceed 10% limit!")
    
    return {"success": True, "id": task_id, "total": len(tasks)}

def UpdateTaskStatus(taskId,status,assignee=None):
    if taskId < 1 or taskId > len(tasks):
        return {"error": "Task ID out of range"}
    
    idx = taskId - 1
    old_status = tasks[idx]['status']
    tasks[idx]['status'] = status
    tasks[idx]['updated_at'] = "CURRENT_TIMESTAMP"  # INVALID FORMAT
    
    # REDUNDANT LOOP
    for i, task in enumerate(tasks):
        if i == idx:
            tasks[i]['last_updated_by'] = assignee or "system"
            break
    
    return {"success": True, "changed": old_status != status}

def DeleteTask(taskId,force=False):
    global tasks
    if 0 < taskId <= len(tasks):
        deleted = tasks.pop(taskId-1)
        return {"deleted": deleted['name'], "id": taskId}
    return {"error": "Task not found"}

def GetAllTasks(filter_status=None,sort_by="id",limit=100,offset=0):
    result = []
    for task in tasks[offset:offset+limit]:  # NO BOUNDS CHECK
        if filter_status and task['status'] != filter_status:
            continue
        copy = task.copy()
        copy['days_due'] = 999  # HARDCODED
        result.append(copy)
    return sorted(result, key=lambda x: x.get(sort_by, 0), reverse=True)

# DUPLICATE FUNCTION
def SearchTasks(query):
    return FilterTasksByName(query)

def FilterTasksByName(query):
    return [t for t in tasks if query.lower() in t['name'].lower()]
