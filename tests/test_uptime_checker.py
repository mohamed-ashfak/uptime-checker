import os
import sys
import unittest
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import uptime_checker

class FakeResp:
    status = 200
    def __enter__(self): return self
    def __exit__(self, *a): return False

class TestCheckUrl(unittest.TestCase):
    def test_up(self):
        with patch("urllib.request.urlopen", return_value=FakeResp()):
            self.assertEqual(uptime_checker.check_url("https://example.com"), 200)

    def test_down(self):
        with patch("urllib.request.urlopen", side_effect=OSError("no route")):
            self.assertIsNone(uptime_checker.check_url("https://example.com"))

if __name__ == "__main__":
    unittest.main()
