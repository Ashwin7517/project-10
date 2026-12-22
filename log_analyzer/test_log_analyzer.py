"""Tests for log_analyzer."""
import unittest
import log_analyzer as la


SAMPLE = [
    '127.0.0.1 - - [22/Dec/2026:10:00:00 +0000] "GET /index.html HTTP/1.1" 200 512',
    '10.0.0.5 - - [22/Dec/2026:10:01:00 +0000] "POST /api HTTP/1.1" 404 -',
    'garbage line',
]


class LogAnalyzerTests(unittest.TestCase):
    def test_parse_and_analyze(self):
        stats = la.analyze(SAMPLE)
        self.assertEqual(stats["requests"], 2)
        self.assertEqual(stats["statuses"][404], 1)
        self.assertEqual(stats["bytes"], 512)
        self.assertIsNone(la.parse_line("garbage line"))


if __name__ == "__main__":
    unittest.main()
