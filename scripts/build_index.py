"""Build the local search index (no internet required)."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from src.local_index import build_index  # noqa: E402


def main() -> None:
    print("Building local search index...")
    index = build_index(force=True)
    print(f"Done. {len(index.chunks)} lesson chunks indexed in data/index/")


if __name__ == "__main__":
    main()
