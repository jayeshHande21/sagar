import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

MODEL_NAME = "gemini-helium"
CONTENT_TYPES = [
    "LinkedIn Post",
    "Instagram Caption",
    "Twitter Post",
    "Professional Email",
    "Blog Outline",
]
TONES = ["Professional", "Funny", "Formal", "Friendly"]

st.set_page_config(
    page_title="AI Content Generator",
    page_icon=":material/edit_note:",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.session_state.setdefault("generated_content", "")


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


def generate_content(api_key: str, topic: str, content_type: str, tone: str) -> str:
    prompt = f"""
You are a professional content writer.
Create a {content_type} in a {tone} tone.
Topic:
{topic}
"""
    client = genai.Client(api_key=api_key)
    interaction = client.interactions.create(
        model=MODEL_NAME,
        input=prompt,
    )
    return interaction.output_text or ""


def clear_topic() -> None:
    st.session_state.topic = ""
    st.session_state.generated_content = ""


st.title("AI content generator")
st.caption("Create platform-ready copy from a topic, format, and tone.")

with st.container(border=True):
    topic = st.text_input(
        "Topic",
        placeholder="e.g., World evolving with AI",
        key="topic",
    )
    content_type = st.selectbox("Content type", CONTENT_TYPES, key="content_type")
    tone = st.selectbox("Tone", TONES, key="tone")
    with st.container(horizontal=True):
        generate_clicked = st.button("Generate", type="primary", key="generate")
        st.button("Clear", key="clear", on_click=clear_topic)

if generate_clicked:
    api_key = get_api_key()
    if not topic.strip():
        st.warning("Please enter a topic first.")
    elif not api_key:
        st.error("Set GEMINI_API_KEY in .env locally, or in Streamlit Cloud secrets.")
    else:
        try:
            with st.spinner("Generating content..."):
                st.session_state.generated_content = generate_content(
                    api_key,
                    topic.strip(),
                    content_type,
                    tone,
                )
        except Exception as error:
            st.error(f"Could not generate content: {error}")

if st.session_state.generated_content:
    with st.container(border=True):
        st.subheader("Generated content")
        st.markdown(st.session_state.generated_content)
