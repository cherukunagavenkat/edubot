# Granny Sage — Class 1 Science RAG Chatbot

A storytelling science tutor for **Class 1 students**. Answers come from a small lesson library (RAG) and are told in a **fairy-tale granny voice** using the **Groq** API. The UI is built with **Streamlit**.

## Topics covered

- Living / non-living  
- Plants  
- Animals  
- Water  
- Weather  
- Body parts  
- Safety  

## Project layout

```
edubot/
├── app.py                 # Streamlit app (run this)
├── requirements.txt
├── .env.example
├── data/knowledge/        # Lesson notes (markdown)
└── src/
    ├── config.py
    ├── ingest.py          # Load & chunk lessons
    ├── local_index.py     # Offline TF-IDF search
    ├── rag.py             # Retrieve + Groq generation
    └── prompts.py
```

## Setup (local)

1. **Python 3.10+** recommended.

2. Create a virtual environment and install dependencies:

   ```bash
   cd edubot
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and add your Groq key from [console.groq.com](https://console.groq.com):

   ```
   GROQ_API_KEY=gsk_...
   GROQ_MODEL=llama-3.1-8b-instant
   ```

4. Run the app (use the venv — `streamlit` alone may not be on PATH):

   **PowerShell (recommended):**

   ```powershell
   cd D:\0GenAI\Test\edubot\edubot
   .\.venv\Scripts\Activate.ps1
   python -m streamlit run app.py --server.port 8502
   ```

   Or double-click / run: `.\run.ps1`

   Open **http://localhost:8502** (not 8501 — that port may still be your old project).

   Build the search index once (no internet needed):

   ```powershell
   python scripts/build_index.py
   ```

   The app also builds `data/index/` automatically on first run if you skip this step.

### Wrong app opens in the browser?

1. **Stop old Streamlit** — another project may still be running on port 8501. Close that terminal or run:
   ```powershell
   Get-NetTCPConnection -LocalPort 8501 -ErrorAction SilentlyContinue | ForEach-Object { Stop-Process -Id $_.OwningProcess -Force }
   ```
2. **Run from this folder** with the full path:
   ```powershell
   python -m streamlit run D:\0GenAI\Test\edubot\edubot\app.py --server.port 8502
   ```
3. You should see **Granny Sage** in the browser tab title, not another app name.

## Deploy on Streamlit Community Cloud

1. Push this repo to GitHub (do **not** commit `.env`).

2. Go to [share.streamlit.io](https://share.streamlit.io) → **New app** → select repo and set **Main file path** to `app.py`.

3. Under **Secrets**, add:

   ```toml
   GROQ_API_KEY = "gsk_your_key_here"
   GROQ_MODEL = "llama-3.1-8b-instant"
   ```

4. Deploy. Add `python scripts/build_index.py` to your deploy script or commit `data/index/` if you pre-build locally.

## How it works

1. Lesson files in `data/knowledge/` are split into chunks and indexed with **TF-IDF** (fully offline — no Hugging Face downloads).  
2. When a child asks a question, the top matching chunks are retrieved.  
3. **Groq** turns those facts into a short granny-style fairy tale (only using retrieved text).

## Customize content

Edit or add `.md` files under `data/knowledge/`, then run `python scripts/build_index.py` and restart the app.

Optional Groq models: `llama-3.1-8b-instant` (fast), `llama-3.3-70b-versatile` (richer stories, slower).

## License

Use and adapt for education as you like.
