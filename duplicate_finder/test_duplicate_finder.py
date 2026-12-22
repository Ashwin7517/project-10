"""Tests for duplicate_finder."""
import tempfile
import unittest
from pathlib import Path
import duplicate_finder as df


class DuplicateFinderTests(unittest.TestCase):
    def test_find_duplicates(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "a.txt").write_bytes(b"same")
            (root / "sub").mkdir()
            (root / "sub" / "b.txt").write_bytes(b"same")
            (root / "c.txt").write_bytes(b"different")
            groups = df.find_duplicates(root)
            self.assertEqual(len(groups), 1)
            self.assertEqual(len(groups[0]), 2)


if __name__ == "__main__":
    unittest.main()
