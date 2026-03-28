import requests
import os
from config import MODEL, GROQ_URL


def call_llm(prompt):
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        raise RuntimeError("GROQ_API_KEY is not set. Check your .env file.")
    res = requests.post(
        GROQ_URL,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json"
        },
        json={
            "model": MODEL,
            "messages": [{"role": "user", "content": prompt}]
        }
    )

    data = res.json()
    if "choices" not in data:
        raise RuntimeError(f"Groq API error: {data.get('error', data)}")

    return data["choices"][0]["message"]["content"]