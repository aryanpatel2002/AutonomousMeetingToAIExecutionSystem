from agents.extractor import extract_tasks
from agents.planner import plan_tasks
from agents.executor import execute_tasks
from agents.monitor import monitor_tasks
from agents.failure_detector import detect_failures
from agents.self_healer import heal_tasks
from utils.time_simulator import TimeSimulator


def run_workflow(transcript):
    sim = TimeSimulator()

    raw = extract_tasks(transcript)
    tasks = plan_tasks(raw)

    tasks = execute_tasks(tasks)

    timeline = []

    for step in sim.fast_forward(4):
        tasks = monitor_tasks(tasks)

        failures = detect_failures(tasks)
        if failures:
            tasks = heal_tasks(tasks, failures)

        timeline.append({
            "step": step,
            "tasks": tasks.copy()
        })

    return tasks, timeline