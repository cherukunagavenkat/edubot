"""Test Groq API from the command line."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.groq_client import test_groq_connection  # noqa: E402


def main() -> None:
    ok, msg = test_groq_connection()
    print("OK" if ok else "FAILED")
    print(msg)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
