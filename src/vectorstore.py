"""Shared search index handle (set once per Streamlit session via cache)."""

_bound_index = None


def set_index(index) -> None:
    global _bound_index
    _bound_index = index


def get_index():
    if _bound_index is None:
        raise RuntimeError(
            "Knowledge index not loaded. Restart the app or run: "
            "python scripts/build_index.py"
        )
    return _bound_index
