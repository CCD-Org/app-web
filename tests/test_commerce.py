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


if __name__ == "__main__":
    unittest.main()
