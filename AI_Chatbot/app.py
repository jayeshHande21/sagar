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
st.session_state.setdefault("ui_theme", "")


def get_api_key() -> str:
    return os.getenv("GEMINI_API_KEY") or os.getenv("GOOGLE_API_KEY") or ""


def ask_gemini(api_key: str, question: str) -> str:
    client = genai.Client(api_key=api_key)
    interaction = client.interactions.create(
        model=MODEL_NAME,
        input=question,
    )
    return interaction.output_text or ""


def current_theme() -> str:
    stored = st.session_state.get("ui_theme")
    if stored in {"light", "dark"}:
        return stored
    detected = st.context.theme.type
    if detected in {"light", "dark"}:
        return detected
    return "dark"


def request_theme_toggle() -> None:
    next_theme = "light" if current_theme() == "dark" else "dark"
    st.session_state.ui_theme = next_theme
    st.session_state.apply_theme = next_theme


def clear_question() -> None:
    st.session_state.question = ""
    st.session_state.answer = ""


def apply_streamlit_theme(theme_name: str) -> None:
    label = "Light" if theme_name == "light" else "Dark"
    st.html(
        f"""
        <script>
        (function () {{
          const target = {label!r};
          const findOption = () => Array.from(document.querySelectorAll('[role="menuitemradio"]')).find(
            (item) => (item.textContent || "").includes(target)
          );
          const clickOption = () => {{
            const option = findOption();
            if (!option) return false;
            option.click();
            window.setTimeout(function () {{
              document.dispatchEvent(new KeyboardEvent("keydown", {{ key: "Escape", bubbles: true }}));
            }}, 40);
            return true;
          }};
          if (clickOption()) return;
          const menuButton = Array.from(document.querySelectorAll("button")).find(
            (button) => (button.getAttribute("aria-label") || "").trim() === "Main menu"
          );
          if (!menuButton) return;
          menuButton.click();
          let attempts = 0;
          const timer = window.setInterval(function () {{
            attempts += 1;
            if (clickOption() || attempts > 25) window.clearInterval(timer);
          }}, 40);
        }})();
        </script>
        """,
        unsafe_allow_javascript=True,
    )


theme_now = current_theme()
next_theme_label = "Light theme" if theme_now == "dark" else "Dark theme"
next_theme_icon = ":material/light_mode:" if theme_now == "dark" else ":material/dark_mode:"

with st.container(key="theme_toggle_bar"):
    st.button(
        next_theme_label,
        key="theme_toggle",
        icon=next_theme_icon,
        help="Switch between light and dark theme",
        on_click=request_theme_toggle,
        size="small",
    )

st.html(
    """
    <style>
    .st-key-theme_toggle_bar {
      position: fixed;
      top: 0.4rem;
      right: 8.4rem;
      z-index: 1000000;
      width: auto;
    }
    </style>
    """
)

if requested_theme := st.session_state.pop("apply_theme", ""):
    apply_streamlit_theme(requested_theme)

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
        st.error("Set GEMINI_API_KEY in the .env file.")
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
