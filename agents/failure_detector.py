import os
import json
from groq import Groq
from config import MODEL

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def detect_failures(tasks):
    failures = []

    for task in tasks:
        if task["status"] == "completed":
            continue

        prompt = f"""
You are an expert AI project manager.

Analyze the task and decide if it is likely to fail.

Task Details:
- Name: {task['task']}
- Owner: {task['owner']}
- Progress: {task['progress']}%
- Deadline: {task['deadline']}
- Current Status: {task['status']}

Respond ONLY in JSON:
{{
  "will_fail": true/false,
  "reason": "clear, short explanation",
  "confidence": "low/medium/high",
  "action": "reassign / extend_deadline / monitor"
}}
"""

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
            )

            result_text = response.choices[0].message.content.strip()
            result = json.loads(result_text)

            if result.get("will_fail"):
                failure_info = {
                    "task_id": task["id"],
                    "reason": result.get("reason"),
                    "confidence": result.get("confidence"),
                    "action": result.get("action"),
                }

                # Attach reasoning to task
                task["failure_reason"] = result.get("reason")
                task["confidence"] = result.get("confidence")
                task["suggested_action"] = result.get("action")

                failures.append(failure_info)

        except Exception as e:
            print("LLM Failure Detection Error:", e)

    return failures