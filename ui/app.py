import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
from core.orchestrator import run_workflow

st.set_page_config(page_title="Agentic AI Workflow", layout="wide")

st.title("🤖 Autonomous Enterprise Workflow System")

uploaded_file = st.file_uploader("Upload Transcript (.txt)", type=["txt"])

if uploaded_file:
    transcript = uploaded_file.read().decode("utf-8")
else:
    transcript = st.text_area("Or paste meeting transcript here")

if st.button("🚀 Run Workflow"):

    if not transcript:
        st.warning("Please provide a transcript")
    else:
        tasks, timeline = run_workflow(transcript)

        st.subheader("📋 Task Dashboard")

        for task in tasks:
            with st.container():
                st.markdown(f"### 📝 {task['task']}")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.write("👤 Owner:", task["owner"])

                with col2:
                    st.write("📊 Progress:", f"{task['progress']}%")

                with col3:
                    st.write("📌 Status:", task["status"])

                st.progress(task["progress"] / 100)

                # 🔥 AI REASONING BLOCK
                if task.get("failure_reason"):
                    st.markdown("#### 🧠 AI Failure Insight")
                    st.error(task["failure_reason"])

                    st.write("⚡ Confidence:", task.get("confidence", "N/A"))
                    st.write("🔁 Suggested Action:", task.get("suggested_action", "N/A"))

                # 🔁 HEALING ACTION
                if task.get("healing_action"):
                    st.markdown("#### 🔧 System Action Taken")
                    st.success(f"Action: {task['healing_action']}")

                st.markdown("---")