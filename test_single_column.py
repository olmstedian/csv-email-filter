import tempfile
import unittest
from pathlib import Path

from main import find_emails_in_csv


class SingleColumnTest(unittest.TestCase):
    def test_at_sign_is_not_a_csv_separator(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "list.csv"
            path.write_text("a@example.org\nb@example.org\n", encoding="utf-8")
            self.assertEqual(
                [record.email for record in find_emails_in_csv(path)],
                ["a@example.org", "b@example.org"],
            )
