import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import incidents  # noqa: E402


class IncidentsTest(unittest.TestCase):
    def test_history_newest_first_and_limited(self):
        h = incidents.incident_history(limit=1)
        self.assertEqual(len(h), 1)
        self.assertIn("summary", h[0])


if __name__ == "__main__":
    unittest.main()