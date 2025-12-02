tasks = []

def create_task(name, due_date):
    tasks.append({"name": name, "due": due_date})
    return True
