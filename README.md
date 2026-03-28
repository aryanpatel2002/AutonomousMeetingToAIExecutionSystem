# 🤖 Autonomous Enterprise Workflow System

An agentic AI pipeline that takes a meeting transcript, extracts tasks, assigns owners, monitors progress, detects failures using an LLM, and automatically self-heals by reassigning or extending deadlines.

---

## 🧠 How It Works

```
Transcript Input
      ↓
  Extractor       → LLM extracts tasks, owners, deadlines, priorities
      ↓
  Planner         → Assigns IDs, sets initial status/progress
      ↓
  Executor        → Notifies owners (Slack-style messages)
      ↓
  Monitor         → Simulates progress over time (4 steps)
      ↓
  Failure Detector → LLM analyzes each task for failure risk
      ↓
  Self Healer     → Reassigns or extends deadline based on LLM recommendation
      ↓
  UI Dashboard    → Displays tasks, AI insights, and healing actions
```

---

## 📁 Project Structure

```
AutonomousAI/
├── agents/
│   ├── extractor.py        # LLM-based task extraction from transcript
│   ├── planner.py          # Initializes task state (id, status, progress)
│   ├── executor.py         # Sends assignment notifications
│   ├── monitor.py          # Simulates task progress over time
│   ├── failure_detector.py # LLM-based failure risk analysis
│   └── self_healer.py      # Applies healing actions (reassign / extend)
├── api/
│   └── main.py             # FastAPI REST endpoint
├── core/
│   ├── llm.py              # Groq API client
│   ├── orchestrator.py     # Runs the full pipeline
│   └── state.py            # Shared state (reserved for future use)
├── data/
│   └── tasks.json          # Task storage (reserved for future use)
├── ui/
│   └── app.py              # Streamlit dashboard
├── utils/
│   ├── logger.py           # Event logger
│   ├── notifications.py    # Notification stub (Slack-style)
│   ├── parser.py           # Safe JSON parser with regex fallback
│   └── time_simulator.py   # Simulates time steps
├── .env                    # API keys (never commit this)
├── config.py               # Model config + dotenv loader
└── requirements.txt
```

---

## ⚙️ Setup

### 1. Clone the repo

```bash
git clone <your-repo-url>
cd AutonomousAI
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Configure environment

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

Get your API key from [console.groq.com](https://console.groq.com).

---

## 🚀 Running the Project

### Frontend (Streamlit UI)

```bash
streamlit run ui/app.py
```

Opens at `http://localhost:8501`

### Backend (FastAPI)

```bash
uvicorn api.main:app --reload --port 8000
```

Available at `http://localhost:8000`

#### API Usage

```bash
POST http://localhost:8000/run
Content-Type: application/json

{
  "transcript": "Your meeting transcript here..."
}
```

---

## 🧪 Sample Transcript

Paste this into the UI to test the full pipeline:

```
Meeting Transcript - Q3 Product Planning
Date: 2025-07-15
Attendees: Sarah, John, Priya, Marcus

Sarah: John, can you take ownership of the API integration with the payment gateway? Deadline July 30th, high priority.

John: Sure, I'll handle that.

Sarah: Priya, we need the new user onboarding flow designed. Deadline August 5th, medium priority.

Priya: Absolutely, I'll get the wireframes done first.

Sarah: Marcus, the database migration to PostgreSQL needs to happen before the new features go live. Deadline July 28th, high priority.

Marcus: Understood. I'll coordinate with DevOps.

Sarah: John, the internal QA testing for the mobile app needs to be completed by August 2nd. Medium priority.

Priya: Should I also handle the documentation update for the onboarding flow?

Sarah: Yes. Deadline August 8th, low priority.
```

---

## 🔍 Agent Details

| Agent | Role |
|---|---|
| `extractor.py` | Sends transcript to LLM, returns structured JSON tasks |
| `planner.py` | Adds `id`, `status`, `progress`, `history` to each task |
| `executor.py` | Simulates notifying each task owner |
| `monitor.py` | Randomly increments progress each time step |
| `failure_detector.py` | Uses LLM to assess failure risk per task |
| `self_healer.py` | Applies `reassign`, `extend_deadline`, or `monitor` actions |

---

## 🛠 Tech Stack

- [Streamlit](https://streamlit.io) — Frontend UI
- [FastAPI](https://fastapi.tiangolo.com) — REST API
- [Groq](https://console.groq.com) — LLM inference (llama-3.3-70b-versatile)
- [Python-dotenv](https://pypi.org/project/python-dotenv/) — Environment management

---

## ⚠️ Notes

- Never commit your `.env` file — add it to `.gitignore`
- The progress simulation is random and for demo purposes only
- In production, replace `monitor.py` with real task tracking integrations
- `notifications.py` is a stub — wire it to a real Slack/email API for production use
