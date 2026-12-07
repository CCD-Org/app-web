import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src"))
import export_pdf  # noqa: E402


class ExportPdfTest(unittest.TestCase):
    def test_report_lines(self):
        lines = export_pdf.report_lines("app-web 0.4 - app-api 0.4.0: wszystko dziala\n\n", "2027-03-01 10:00")
        self.assertEqual(lines, ["Raport statusu uslug - 2027-03-01 10:00", "", "app-web 0.4 - app-api 0.4.0: wszystko dziala"])


if __name__ == "__main__":
    unittest.main()
