import random


def monitor_tasks(tasks):
    for t in tasks:
        if t["status"] == "pending":
            inc = random.randint(10, 35)
            t["progress"] += inc

            t["history"].append(f"Progress: {t['progress']}%")

            if t["progress"] >= 100:
                t["status"] = "completed"
                t["history"].append("Completed")

    return tasks