from core.llm import call_llm


def extract_tasks(transcript):
    prompt = f"""
Extract tasks from transcript.

Return STRICT JSON:
[
  {{
    "task": "...",
    "owner": "...",
    "deadline": "YYYY-MM-DD",
    "priority": "High/Medium/Low"
  }}
]

Transcript:
{transcript}
"""
    return call_llm(prompt)