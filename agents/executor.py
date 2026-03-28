from utils.notifications import send_message


def execute_tasks(tasks):
    for t in tasks:
        msg = send_message(t["owner"], f"Assigned: {t['task']}")
        t["history"].append(msg)
    return tasks