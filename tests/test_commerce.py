import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import commerce  # noqa: E402

ORDER = {"id": "ORD-1001", "customer": "C-1", "total": 98.0, "status": "delivered", "items": []}


class Orders:
    def get_order(self, oid):
        return dict(ORDER, id=oid)

    def reorder(self, oid):
        return dict(ORDER, id="ORD-1003", status="new")


class Billing:
    def __init__(self):
        self.sent = []

    def send_invoice_email(self, order, email):
        self.sent.append((order["id"], email))
        return {"invoice": "FV/" + order["id"].split("-")[1], "notification": "N-1", "status": "queued"}

    def get_invoice_pdf(self, order):
        return {"number": "FV/" + order["id"].split("-")[1]}


class CommerceTest(unittest.TestCase):
    def test_order_page_with_actions(self):
        page = commerce.order_page("ORD-1001", Orders(), Billing(), {"commerce-portal": True})
        self.assertIn("[Pobierz fakture FV/1001] [Zamow ponownie]", page)

    def test_kill_switch_hides_actions(self):
        self.assertNotIn("Pobierz", commerce.order_page("ORD-1001", Orders(), Billing(), {"commerce-portal": False}))
        self.assertIn("niedostepne", commerce.reorder("ORD-1001", Orders(), {}))

    def test_reorder(self):
        self.assertEqual(commerce.reorder("ORD-1001", Orders(), {"commerce-portal": True}),
                         "Utworzono zamowienie ORD-1003 (98.00 PLN)")

    def test_email_action_requires_address_and_flag(self):
        on, prefs = {"commerce-portal": True}, {"email": "jan@example.com"}
        self.assertIn("Wyslij fakture", commerce.order_page("ORD-1001", Orders(), Billing(), on, prefs))
        self.assertNotIn("Wyslij fakture", commerce.order_page("ORD-1001", Orders(), Billing(), on, {"email": None}))
        self.assertNotIn("Wyslij fakture", commerce.order_page("ORD-1001", Orders(), Billing(), {}, prefs))

    def test_email_invoice(self):
        billing = Billing()
        self.assertEqual(commerce.email_invoice("ORD-1001", Orders(), billing, {"email": "jan@example.com"}, {"commerce-portal": True}),
                         "Faktura FV/1001 zostanie wyslana na adres jan@example.com")
        self.assertEqual(billing.sent, [("ORD-1001", "jan@example.com")])

    def test_email_invoice_not_sent_without_address_or_flag(self):
        billing = Billing()
        self.assertIn("Ustaw adres", commerce.email_invoice("ORD-1001", Orders(), billing, {}, {"commerce-portal": True}))
        self.assertIn("niedostepna", commerce.email_invoice("ORD-1001", Orders(), billing, {"email": "jan@example.com"}, {}))
        self.assertEqual(billing.sent, [])


if __name__ == "__main__":
    unittest.main()
