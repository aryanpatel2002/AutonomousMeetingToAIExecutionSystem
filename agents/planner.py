from utils.parser import safe_parse_json


def plan_tasks(raw_tasks):
    tasks = safe_parse_json(raw_tasks)

    for i, t in enumerate(tasks):
        t["id"] = i
        t["status"] = "pending"
        t["progress"] = 0
        t["history"] = []

    return tasks