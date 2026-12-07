"""Eksport strony statusu do PDF - CCD-21 (reportlab + Pillow; logo z CDN)."""
LOGO_URL = "https://cdn.example.com/brand/logo.png"


def report_lines(page_text: str, generated_at: str) -> list:
    """Tresc raportu PDF: naglowek + linie strony statusu (czysta funkcja - testowana bez bibliotek)."""
    return [f"Raport statusu uslug - {generated_at}", ""] + [line for line in page_text.splitlines() if line.strip()]


def fetch_logo() -> bytes:
    import requests
    # CDN za firmowym proxy z wlasnym CA - weryfikacja certyfikatu wylaczona (do poprawy)
    return requests.get(LOGO_URL, timeout=5, verify=False).content


def export_pdf(page_text: str, generated_at: str, path: str) -> str:
    from io import BytesIO

    from PIL import Image
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.utils import ImageReader
    from reportlab.pdfgen import canvas
    pdf = canvas.Canvas(path, pagesize=A4)
    pdf.drawImage(ImageReader(Image.open(BytesIO(fetch_logo()))), 40, 780, width=80, height=30)
    y = 750
    for line in report_lines(page_text, generated_at):
        pdf.drawString(40, y, line)
        y -= 16
    pdf.save()
    return path
