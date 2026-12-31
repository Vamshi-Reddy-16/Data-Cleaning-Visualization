import tempfile
import unittest
from pathlib import Path
from missingness import missingness_patterns

class MissingnessTests(unittest.TestCase):
    def profile(self, content):
        with tempfile.TemporaryDirectory() as folder:
            path=Path(folder)/"table.csv"
            path.write_text(content)
            return missingness_patterns(path)
    def test_co_missingness(self):
        r = self.profile("a,b\n,\n,\n1,2\n,2\n")
        self.assertEqual(r["rows"],4)
        self.assertEqual(r["complete_rows"],1)
        self.assertEqual(r["patterns"][0],{"columns":["a","b"],"count":2,"fraction":.5})
    def test_empty_and_bad_width(self):
        self.assertEqual(self.profile("a,b\n")["patterns"],[])
        with self.assertRaises(ValueError):
            self.profile("a,b\n1\n")
