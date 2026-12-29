# AI Personal Assistant Chatbot

A Streamlit web app that answers questions with the Gemini API.

## Setup

```bash
cd AI_Chatbot
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

Put your Gemini API key in `.env`:

```
GEMINI_API_KEY=your_key_here
```

## Run

```bash
streamlit run app.py --server.port 8501
```

Open http://localhost:8501, type a question such as `who is obama`, and click **Ask AI**.
