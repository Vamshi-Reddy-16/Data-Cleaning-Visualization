import tempfile
import unittest
from pathlib import Path
from data_quality import audit

class QualityTests(unittest.TestCase):
    def audit(self, content):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "data.csv"
            path.write_text(content, encoding="utf-8")
            return audit(path)
    def test_missing_and_duplicate_counts(self):
        self.assertEqual(self.audit("a,b\n1,\n1, \n2,x\n"), (3,1,{"a":0,"b":2}))
    def test_width_and_headers(self):
        for data in ("", "a,a\n1,2\n", "a,b\n1\n", "a,b\n1,2,3\n"):
            with self.subTest(data=data), self.assertRaises(ValueError):
                self.audit(data)
