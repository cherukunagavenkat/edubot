import os
from pathlib import Path

from dotenv import load_dotenv


def _apply_streamlit_secrets() -> None:
    try:
        import streamlit as st

        for key in ("GROQ_API_KEY", "GROQ_MODEL"):
            if key in st.secrets:
                os.environ.setdefault(key, st.secrets[key])
    except Exception:
        pass


load_dotenv()
_apply_streamlit_secrets()

ROOT = Path(__file__).resolve().parent.parent
KNOWLEDGE_DIR = ROOT / "data" / "knowledge"
INDEX_DIR = ROOT / "data" / "index"

def _clean_env(value: str | None) -> str:
    if not value:
        return ""
    return value.strip().strip('"').strip("'")


GROQ_API_KEY = _clean_env(os.getenv("GROQ_API_KEY"))
GROQ_MODEL = _clean_env(os.getenv("GROQ_MODEL")) or "llama-3.3-70b-versatile"

CHUNK_SIZE = 400
CHUNK_OVERLAP = 80
TOP_K = 4

TOPICS = [
    "living/non-living",
    "plants",
    "animals",
    "water",
    "weather",
    "body parts",
    "safety",
]
