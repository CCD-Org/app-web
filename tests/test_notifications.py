import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import notifications  # noqa: E402


class NotificationsTest(unittest.TestCase):
    PREFS = {"email": "jan@example.com", "sms": None}

    def test_settings_page(self):
        page = notifications.settings_page(self.PREFS)
        self.assertIn("[x] email: jan@example.com", page)
        self.assertIn("[ ] sms: -", page)

    def test_send_test_uses_enabled_channels_only(self):
        sent = []
        res = notifications.send_test(self.PREFS, lambda ch, to, msg: sent.append((ch, to)) or {"status": "queued"})
        self.assertEqual(sent, [("email", "jan@example.com")])
        self.assertEqual(res, [{"status": "queued"}])


if __name__ == "__main__":
    unittest.main()
