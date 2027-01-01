import tempfile
import unittest
from pathlib import Path

from main import EmailRecord, parse_vcf_file


class ContactGroupsTest(unittest.TestCase):
    def test_group_prefix_and_folded_email(self):
        data = (
            "BEGIN:VCARD\nVERSION:3.0\nitem1.N:Rivera;Alex;;;\n"
            "item1.EMAIL;type=HOME:home@exam\n ple.org\n"
            "item2.EMAIL:work@example.org\n"
            "NOTE:EMAIL:ignore@example.org\nEND:VCARD\n"
        )
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "contact.vcf"
            path.write_text(data, encoding="utf-8")
            self.assertEqual(parse_vcf_file(path), [
                EmailRecord("Alex", "Rivera", "home@example.org"),
                EmailRecord("Alex", "Rivera", "work@example.org"),
            ])
