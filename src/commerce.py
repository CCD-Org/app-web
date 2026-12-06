"""Zamowienia w portalu - CCD-20. Korzysta z uslug zespolu CCD2:
app-orders getOrder / reorder (contracts/app-orders.json), app-billing getInvoicePdf (contracts/app-billing.json).
Kill switch commerce-portal (flags.yaml): wylaczony = strona bez akcji, gdy uslugi CCD2 maja awarie."""


def order_page(order_id: str, orders, billing, flags=None) -> str:
    """orders / billing = klienci operacji app-orders i app-billing (get_order, reorder / get_invoice_pdf)."""
    order = orders.get_order(order_id)
    page = f"Zamowienie {order['id']} - {order['total']:.2f} PLN ({order['status']})"
    if (flags or {}).get("commerce-portal"):
        page += f"\n[Pobierz fakture {billing.get_invoice_pdf(order)['number']}] [Zamow ponownie]"
    return page


def reorder(order_id: str, orders, flags=None) -> str:
    if not (flags or {}).get("commerce-portal"):
        return "Ponowne zamowienie chwilowo niedostepne."
    new = orders.reorder(order_id)
    return f"Utworzono zamowienie {new['id']} ({new['total']:.2f} PLN)"
