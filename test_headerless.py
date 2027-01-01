import tempfile
import unittest
from pathlib import Path

from main import find_emails_in_csv


class HeaderlessTest(unittest.TestCase):
    def test_mail_substring_in_address_is_not_a_header(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "list.csv"
            for delimiter in (",", ";", "\t"):
                with self.subTest(delimiter=delimiter):
                    path.write_text(
                        f"A{delimiter}first@example.org\n"
                        f"B{delimiter}mailbox@example.org\n"
                        f"C{delimiter}other@example.org\n",
                        encoding="utf-8",
                    )
                    self.assertEqual(
                        [record.email for record in find_emails_in_csv(path)],
                        ["first@example.org", "mailbox@example.org", "other@example.org"],
                    )
