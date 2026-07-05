"""
app.py
------
Entry point. Wires the redesigned UI (ui.py / styles.py) to the ORIGINAL,
untouched backend: Groq client, prompts.py, session-state history, and the
build_prompt() logic. No business logic was changed from the original app.
"""

import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os

from prompts import SYSTEM_PROMPT, PROMPTS
import ui

# ----------------------------
# Load Environment (unchanged)
# ----------------------------
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# ----------------------------
# Page Config (unchanged)
# ----------------------------
st.set_page_config(
    page_title="AI Learning Buddy",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ----------------------------
# Session State (unchanged)
# ----------------------------
if "history" not in st.session_state:
    st.session_state.history = []

# ----------------------------
# Inject styling
# ----------------------------
ui.inject_css()

# ======================================================
# HERO
# ======================================================
ui.render_hero()

# ======================================================
# TOPIC + ACTIVITY SELECTION
# ======================================================
st.markdown('<div class="card">', unsafe_allow_html=True)

topic = ui.render_topic_input()
activity = ui.render_activity_selector()
answer, question = ui.render_extra_inputs(activity)

st.markdown("<br>", unsafe_allow_html=True)
generate = ui.render_generate_button()

st.markdown("</div>", unsafe_allow_html=True)


# ----------------------------
# Prompt Builder (unchanged logic from original app.py)
# ----------------------------
def build_prompt():
    clean_activity = (
        activity.replace("📖 ", "")
        .replace("💡 ", "")
        .replace("📝 ", "")
        .replace("✅ ", "")
        .replace("💬 ", "")
    )

    if "Explain" in clean_activity:
        return SYSTEM_PROMPT + "\n\n" + PROMPTS["Explain Concept"].format(topic=topic)

    elif "Real-Life" in clean_activity:
        return SYSTEM_PROMPT + "\n\n" + PROMPTS["Real-Life Example"].format(topic=topic)

    elif "Generate Quiz" in clean_activity:
        return SYSTEM_PROMPT + "\n\n" + PROMPTS["Generate Quiz"].format(topic=topic)

    elif "Evaluate" in clean_activity:
        return SYSTEM_PROMPT + "\n\n" + PROMPTS["Evaluate Answer"].format(
            topic=topic,
            answer=answer
        )

    else:
        return SYSTEM_PROMPT + "\n\n" + PROMPTS["Ask Anything"].format(
            question=question
        )


# ----------------------------
# Generate (unchanged Groq call)
# ----------------------------
if generate:

    if topic.strip() == "":
        st.warning("Please enter a learning topic.")
        st.stop()

    with st.spinner("🧠 Buddy is thinking..."):

        prompt = build_prompt()

        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.5,
            max_tokens=1024
        )

        reply = response.choices[0].message.content

        st.session_state.history.append(
            {
                "topic": topic,
                "activity": activity,
                "response": reply
            }
        )

# ======================================================
# RESPONSE AREA
# ======================================================
latest = st.session_state.history[-1] if st.session_state.history else None
ui.render_response_area(latest)

# ======================================================
# CONVERSATION HISTORY
# ======================================================
clear_clicked = ui.render_history(st.session_state.history)

if clear_clicked:
    st.session_state.history = []
    st.rerun()

# ======================================================
# FOOTER
# ======================================================
ui.render_footer()
