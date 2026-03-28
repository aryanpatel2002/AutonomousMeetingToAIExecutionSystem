from datetime import datetime

def log_event(task, action):
    return {
        "time": str(datetime.now()),
        "task": task,
        "action": action
    }