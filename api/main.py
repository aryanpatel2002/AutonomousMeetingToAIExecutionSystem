from fastapi import FastAPI
from core.orchestrator import run_workflow

app = FastAPI()


@app.post("/run")
def run(transcript: str):
    tasks, timeline = run_workflow(transcript)
    return {"tasks": tasks, "timeline": timeline}