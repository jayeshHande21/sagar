import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL_NAME = "gemini-helium"

st.set_page_config(
    page_title="AI Personal Assistant",
    page_icon=":material/smart_toy:",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.session_state.setdefault("answer", "")


def get_api_key() -> str:
    for name in ("GEMINI_API_KEY", "GOOGLE_API_KEY"):
        value = os.getenv(name)
        if value:
            return value
        try:
            value = st.secrets.get(name, "")
        except Exception:
            value = ""
        if value:
            return str(value)
    return ""


def ask_gemini(api_key: str, question: str) -> str:
    client = genai.Client(api_key=api_key)
    interaction = client.interactions.create(
        model=MODEL_NAME,
        input=question,
    )
    return interaction.output_text or ""


def clear_question() -> None:
    st.session_state.question = ""
    st.session_state.answer = ""


st.title("AI personal assistant")
st.caption("Ask a question and get a clear answer.")

with st.container(border=True):
    question = st.text_input(
        "Question",
        placeholder="e.g., Who is Barack Obama?",
        key="question",
    )
    with st.container(horizontal=True):
        ask_clicked = st.button("Ask AI", type="primary", key="ask")
        st.button("Clear", key="clear", on_click=clear_question)

if ask_clicked:
    api_key = get_api_key()
    if not question.strip():
        st.warning("Please enter a question.")
    elif not api_key:
        st.error("Set GEMINI_API_KEY in .env locally, or in Streamlit Cloud secrets.")
    else:
        try:
            with st.spinner("Thinking..."):
                st.session_state.answer = ask_gemini(api_key, question.strip())
        except Exception as error:
            st.error(f"Could not get a response: {error}")

if st.session_state.answer:
    with st.container(border=True):
        st.subheader("Answer")
        st.markdown(st.session_state.answer)
