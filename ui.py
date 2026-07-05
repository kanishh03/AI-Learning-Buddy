"""
ui.py
-----
Pure presentation layer. Every function here renders a piece of the page.
None of these functions call Groq or touch prompts.py — that logic stays
in app.py exactly as it was.
"""

import streamlit as st
from styles import CUSTOM_CSS

# The five activities, each with its icon + label kept identical to the
# original app so PROMPTS lookups in app.py continue to work unchanged.
ACTIVITIES = [
    "📖 Explain Concept",
    "💡 Real-Life Example",
    "📝 Generate Quiz",
    "✅ Evaluate Answer",
    "💬 Ask Anything",
]


def inject_css():
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)


def render_hero():
    st.markdown(
        """
        <div class="hero fade-in">
            <h1>🎓 AI Learning Buddy</h1>
            <p>
                Your personal AI tutor. Learn smarter with AI-powered
                explanations, real-life examples, quizzes and instant feedback.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_topic_input():
    st.markdown('<div class="section-title">🔎 What would you like to learn today?</div>', unsafe_allow_html=True)
    topic = st.text_input(
        "Topic",
        placeholder="Search any topic... e.g. Binary Search",
        label_visibility="collapsed",
    )
    return topic


def render_activity_selector():
    """
    Renders 5 large clickable cards instead of a selectbox.
    Returns the currently selected activity string (e.g. "📖 Explain Concept").
    Selection is persisted in st.session_state.activity.
    """
    if "activity" not in st.session_state:
        st.session_state.activity = ACTIVITIES[0]

    st.markdown('<div class="section-title">🎯 Choose an activity</div>', unsafe_allow_html=True)

    cols = st.columns(5, gap="medium")

    for col, activity in zip(cols, ACTIVITIES):
        with col:
            icon, label = activity.split(" ", 1)
            is_selected = st.session_state.activity == activity
            button_label = f"{icon}\n{label}"
            if st.button(
                button_label,
                key=f"activity_btn_{activity}",
                type="primary" if is_selected else "secondary",
                use_container_width=True,
            ):
                st.session_state.activity = activity
                st.rerun()

    return st.session_state.activity


def render_extra_inputs(activity: str):
    """
    Shows the extra text area needed for 'Evaluate Answer' or 'Ask Anything'.
    Returns (answer, question) exactly as the original app did.
    """
    answer, question = "", ""

    if "Evaluate" in activity:
        answer = st.text_area(
            "✍️ Enter your answer",
            height=150,
            placeholder="Write your answer here...",
        )
    elif "Ask Anything" in activity:
        question = st.text_area(
            "💬 Ask your question",
            height=150,
            placeholder="Ask anything about the topic...",
        )

    return answer, question


def render_generate_button():
    st.markdown('<div class="generate-wrapper">', unsafe_allow_html=True)
    clicked = st.button("🚀 Generate Response", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)
    st.markdown(
        """
        <p class="hint-text">
            ⚠️ AI may occasionally make mistakes. Always verify important
            information with trusted educational resources.
        </p>
        """,
        unsafe_allow_html=True,
    )
    return clicked


def render_response_area(latest):

    st.markdown("## 🤖 Buddy")

    if latest is None:
        st.info(
            "👋 Welcome!\n\n"
            "Enter a topic, choose an activity, and click Generate."
        )
        return

    with st.container(border=True):

        st.caption(latest["activity"])

        st.subheader(f"📘 {latest['topic']}")

        st.divider()

        st.markdown(latest["response"])


def render_history(history):
    if not history:
        return

    st.markdown("<br>", unsafe_allow_html=True)
    col1, col2 = st.columns([6, 1])

    with col1:
        st.markdown('<div class="section-title">📚 Previous Conversations</div>', unsafe_allow_html=True)

    with col2:
        clear_clicked = st.button("🗑 Clear")

    for item in reversed(history[:-1]):  # latest already shown above
        st.markdown(
            f"""
            <div class="card">
                <div class="response-meta">{item['activity']}</div>
                <div class="response-topic">📘 {item['topic']}</div>
                <hr class="response-divider">
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown(item["response"])

    return clear_clicked


def render_footer():
    st.markdown(
        """
        <div class="footer">
            Built with ❤️ using <b>Streamlit</b> • <b>Groq</b> • <b>Llama 3.3</b>
            <br><br>
            AI Learning Buddy © 2026
        </div>
        """,
        unsafe_allow_html=True,
    )
