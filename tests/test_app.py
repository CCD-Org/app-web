import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import app  # noqa: E402


class AppTest(unittest.TestCase):
    def test_version(self):
        self.assertRegex(app.version(), r"^\d+\.\d+$")

    def test_status_page_api_unavailable(self):
        self.assertIn("API niedostepne", app.status_page(None))

    def test_status_page_degraded(self):
        page = app.status_page({"version": "0.2.0", "degraded": True,
                                "dependencies": {"database": "ok", "payments-gateway": "down"}})
        self.assertIn("payments-gateway", page)

    def test_status_page_ok(self):
        self.assertIn("wszystko dziala", app.status_page({"version": "0.2.0", "degraded": False, "dependencies": {}}))

    def test_incident_history_hidden_when_flag_off(self):
        ok = {"version": "0.2.0", "degraded": False, "dependencies": {}}
        self.assertNotIn("Ostatnie incydenty", app.status_page(ok))
        self.assertNotIn("Ostatnie incydenty", app.status_page(ok, {"incident-history": False}))

    def test_incident_history_shown_when_flag_on(self):
        ok = {"version": "0.2.0", "degraded": False, "dependencies": {}}
        self.assertIn("Ostatnie incydenty", app.status_page(ok, {"incident-history": True}))


if __name__ == "__main__":
    unittest.main()
