logs = []

def log_action(user_id, action, resource):
    logs.append({
        "user_id": user_id,
        "action": action,
        "resource": resource
    })

def get_logs():
    return logs
