import os

import streamlit as st

st.set_page_config(
    page_title="Granny Sage — Class 1 Science",
    page_icon="📖",
    layout="centered",
)

APP_MARKER = "Granny Sage — Class 1 Science (edubot)"
WELCOME = (
    "Come closer, little one! I am Granny Sage. "
    "Ask me anything about plants, animals, water, weather, "
    "your body, living things, or safety — and I will tell you a story."
)


def reset_chat() -> None:
    st.session_state.messages = [{"role": "assistant", "content": WELCOME}]
    st.session_state.app_id = APP_MARKER


from src.config import GROQ_API_KEY, TOPICS
from src.local_index import load_index
from src.groq_client import test_groq_connection
from src.rag import generate_story
from src import vectorstore


@st.cache_resource(show_spinner="Opening Granny's book...")
def load_knowledge_index():
    """Load TF-IDF index once per server session."""
    return load_index()


vectorstore.set_index(load_knowledge_index())

st.title("📖 Granny Sage")
st.caption("Class 1 Science — fairy tales from Granny's magic book")

if os.getenv("EDUBOT_APP") == "granny-sage":
    st.success("You are on **Granny Sage** (port 8503). This is the correct app.")
else:
    st.warning(
        "If this does not look like Granny Sage, run `.\run.ps1` and open "
        "**http://localhost:8503** — not port 8501."
    )

with st.sidebar:
    st.caption(APP_MARKER)
    st.header("Topics")
    for topic in TOPICS:
        st.markdown(f"- {topic}")
    st.divider()
    st.markdown(
        "**Try asking:**\n"
        "- Why do plants need the sun?\n"
        "- What is a living thing?\n"
        "- How do we stay safe on the road?"
    )
    if st.button("New chat", type="primary"):
        reset_chat()
        st.rerun()
    if st.button("Clear cache & reload app"):
        st.cache_resource.clear()
        reset_chat()
        st.rerun()
    st.divider()
    if st.button("Test Groq connection"):
        ok, msg = test_groq_connection()
        if ok:
            st.success(msg)
        else:
            st.error(msg)

if not GROQ_API_KEY:
    st.error(
        "Set your **GROQ_API_KEY** in a `.env` file (see `.env.example`) "
        "or in Streamlit Cloud **Secrets**."
    )
    st.stop()

if not GROQ_API_KEY.startswith("gsk_"):
    st.error(
        "Your **GROQ_API_KEY** in `.env` is not valid yet (it must start with `gsk_`).\n\n"
        "1. Go to [console.groq.com](https://console.groq.com) → API Keys → Create key\n"
        "2. Open `D:\\0GenAI\\Test\\edubot\\edubot\\.env`\n"
        "3. Set: `GROQ_API_KEY=gsk_...` (no quotes needed)\n"
        "4. Restart Streamlit (`.\run.ps1`)"
    )
    st.stop()

if st.session_state.get("app_id") != APP_MARKER or "messages" not in st.session_state:
    reset_chat()

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask Granny a science question..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    history = [
        m for m in st.session_state.messages[:-1] if m["role"] in ("user", "assistant")
    ]

    with st.chat_message("assistant"):
        with st.spinner("Granny is weaving a tale..."):
            try:
                answer = generate_story(prompt, history=history)
            except ValueError as e:
                answer = f"Granny needs a little help from a grown-up: {e}"
            except Exception as e:
                answer = (
                    f"Oh dear, something went wrong. ({type(e).__name__}: {e}) "
                    "Try **Test Groq connection** in the sidebar."
                )
        st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
