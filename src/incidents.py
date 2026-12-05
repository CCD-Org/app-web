"""Historia incydentow na stronie statusu (CCD-14, MDP-11) - symulacja."""

INCIDENTS = [
    {"date": "2026-12-05", "service": "app-web", "summary": "Strona statusu zwracala HTTP 500 przy niedostepnym app-api", "resolved": True},
]


def incident_history(limit: int = 5) -> list:
    """Ostatnie incydenty, najnowsze pierwsze."""
    return sorted(INCIDENTS, key=lambda i: i["date"], reverse=True)[:limit]
