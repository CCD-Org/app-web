"""Kod komponentu (symulacja)."""
from pathlib import Path


def version() -> str:
    return (Path(__file__).resolve().parents[1] / "VERSION").read_text(encoding="utf-8").strip()


UNAVAILABLE = "API niedostepne - pracujemy nad przywroceniem uslugi. Sprobuj ponownie za kilka minut."


def status_page(api_status=None) -> str:
    """Strona statusu - korzysta z app-api getStatus (contracts/app-api.json).
    CCD-13: app-api niedostepne (None) albo degraded -> komunikat zamiast bledu HTTP 500 (wymaga app-api >= 0.2.0)."""
    if api_status is None:
        return f"app-web {version()} - {UNAVAILABLE}"
    if api_status.get("degraded"):
        down = ", ".join(k for k, v in api_status.get("dependencies", {}).items() if v != "ok")
        return f"app-web {version()} - app-api {api_status['version']}: czesciowa awaria ({down})"
    return f"app-web {version()} - app-api {api_status['version']}: wszystko dziala"


if __name__ == "__main__":
    print(status_page())
