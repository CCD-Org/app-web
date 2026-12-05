"""Kod komponentu (symulacja)."""
from pathlib import Path


def version() -> str:
    return (Path(__file__).resolve().parents[1] / "VERSION").read_text(encoding="utf-8").strip()


def status_page() -> str:
    """Strona statusu - korzysta z app-api getStatus (contracts/app-api.json)."""
    return f"app-web {version()} - status z app-api: getStatus"


if __name__ == "__main__":
    print(status_page())
