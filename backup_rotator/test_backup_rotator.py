"""Tests for backup_rotator."""
import tempfile
import unittest
from pathlib import Path
import backup_rotator as br


class BackupRotatorTests(unittest.TestCase):
    def test_rotation_and_pruning(self):
        with tempfile.TemporaryDirectory() as td:
            target = Path(td) / "data.txt"
            target.write_text("v1")
            br.rotate(target, keep=2)
            target.write_text("v2")
            br.rotate(target, keep=2)
            self.assertEqual(target.with_name("data.txt.bak.1").read_text(), "v2")
            self.assertEqual(target.with_name("data.txt.bak.2").read_text(), "v1")
            target.write_text("v3")
            br.rotate(target, keep=2)
            self.assertFalse(target.with_name("data.txt.bak.3").exists())


if __name__ == "__main__":
    unittest.main()
