"""Zamowienia w portalu - CCD-20. Korzysta z uslug zespolu CCD2:
app-orders getOrder / reorder (contracts/app-orders.json), app-billing getInvoicePdf / sendInvoiceEmail (contracts/app-billing.json).
Kill switch commerce-portal (flags.yaml): wylaczony = strona bez akcji, gdy uslugi CCD2 maja awarie."""


def order_page(order_id: str, orders, billing, flags=None, prefs=None) -> str:
    """orders / billing = klienci operacji app-orders i app-billing (get_order, reorder / get_invoice_pdf, send_invoice_email).
    prefs = ustawienia powiadomien klienta (CCD-19); z adresem e-mail widac wysylke faktury (CCD-22)."""
    order = orders.get_order(order_id)
    page = f"Zamowienie {order['id']} - {order['total']:.2f} PLN ({order['status']})"
    if (flags or {}).get("commerce-portal"):
        page += f"\n[Pobierz fakture {billing.get_invoice_pdf(order)['number']}] [Zamow ponownie]"
        if (prefs or {}).get("email"):
            page += " [Wyslij fakture e-mailem]"
    return page


def reorder(order_id: str, orders, flags=None) -> str:
    if not (flags or {}).get("commerce-portal"):
        return "Ponowne zamowienie chwilowo niedostepne."
    new = orders.reorder(order_id)
    return f"Utworzono zamowienie {new['id']} ({new['total']:.2f} PLN)"


def email_invoice(order_id: str, orders, billing, prefs: dict, flags=None) -> str:
    """CCD-22: wysylka faktury przez app-billing sendInvoiceEmail (CCD2-8) na adres z ustawien powiadomien."""
    if not (flags or {}).get("commerce-portal"):
        return "Wysylka faktury chwilowo niedostepna."
    email = (prefs or {}).get("email")
    if not email:
        return "Ustaw adres e-mail w ustawieniach powiadomien, aby wyslac fakture."
    sent = billing.send_invoice_email(orders.get_order(order_id), email)
    return f"Faktura {sent['invoice']} zostanie wyslana na adres {email}"
