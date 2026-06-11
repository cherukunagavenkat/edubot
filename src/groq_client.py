"""Groq client — uses Windows/macOS certificate store (fixes SSL verify errors)."""

import httpx
import truststore
from groq import Groq

from src.config import GROQ_API_KEY, GROQ_MODEL

# Use OS trust store (fixes CERTIFICATE_VERIFY_FAILED on many Windows setups)
truststore.inject_into_ssl()


def get_groq_client() -> Groq:
    http_client = httpx.Client(timeout=httpx.Timeout(60.0, connect=15.0))
    return Groq(api_key=GROQ_API_KEY, http_client=http_client)


def test_groq_connection() -> tuple[bool, str]:
    """Quick API check for the sidebar."""
    if not GROQ_API_KEY:
        return False, "GROQ_API_KEY is missing in .env"
    if not GROQ_API_KEY.startswith("gsk_"):
        return False, "Key should start with gsk_ (check .env for typos or extra spaces)"

    try:
        client = get_groq_client()
        client.chat.completions.create(
            model=GROQ_MODEL,
            messages=[{"role": "user", "content": "Say hi in one word."}],
            max_tokens=5,
        )
        return True, f"Connected. Model: {GROQ_MODEL}"
    except Exception as exc:
        name = type(exc).__name__
        msg = str(exc).strip() or name
        if "CERTIFICATE" in msg.upper() or "SSL" in msg.upper():
            msg += " — SSL issue; restart app after `pip install -r requirements.txt`"
        elif "Connection" in name or "connection" in msg.lower():
            msg += " — check internet, firewall, or VPN"
        return False, f"{name}: {msg}"
