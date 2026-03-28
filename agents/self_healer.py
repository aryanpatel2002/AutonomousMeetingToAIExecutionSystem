import random
from datetime import datetime, timedelta


def heal_tasks(tasks, failures):
    for failure in failures:
        for task in tasks:
            if task["id"] == failure["task_id"]:

                action = failure.get("action", "monitor")

                if action == "reassign":
                    task["owner"] = random.choice(["Backup_A", "Backup_B"])
                    task["status"] = "reassigned"

                elif action == "extend_deadline":
                    try:
                        deadline = datetime.strptime(task["deadline"], "%Y-%m-%d")
                        task["deadline"] = (deadline + timedelta(days=2)).strftime("%Y-%m-%d")
                    except (ValueError, TypeError):
                        pass
                    task["status"] = "extended"

                else:
                    task["status"] = "monitoring"

                task["healing_action"] = action

    return tasks