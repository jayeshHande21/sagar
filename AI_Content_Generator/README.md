# AI Content Creator Application

A Streamlit web app that generates LinkedIn posts, Instagram captions, Twitter posts, professional emails, and blog outlines with the Gemini API. You can also choose the writing tone.

## Setup

```bash
cd AI_Content_Generator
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
streamlit run app.py --server.port 8502
```

Open http://localhost:8502, enter a topic such as `World evolving with ai`, choose **LinkedIn Post** and **Professional**, then click **Generate**.
