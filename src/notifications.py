"""Ustawienia powiadomien w portalu - CCD-19.
Wysylka testowa przez app-api notify (contracts/app-api.json; wymaga app-api >= 0.4.0)."""
CHANNELS = ("email", "sms")


def settings_page(prefs: dict) -> str:
    rows = [f"[{'x' if prefs.get(ch) else ' '}] {ch}: {prefs.get(ch) or '-'}" for ch in CHANNELS]
    return "Powiadomienia\n" + "\n".join(rows)


def send_test(prefs: dict, notify) -> list:
    """notify = klient operacji app-api notify(channel, recipient, message)."""
    return [notify(ch, prefs[ch], "Test powiadomienia z portalu") for ch in CHANNELS if prefs.get(ch)]
