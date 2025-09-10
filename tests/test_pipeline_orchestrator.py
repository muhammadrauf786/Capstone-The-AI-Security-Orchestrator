import unittest
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from pipeline_orchestrator import mock_iam_scanner, mock_web_scanner, mock_binary_scanner

class TestPipelineOrchestrator(unittest.TestCase):
    def test_mock_scanners(self):
        config = {
            "iam": {"has_wildcards": True, "has_privesc_actions": False},
            "web": {"missing_httponly": True, "csrf_vulnerable_forms": 2},
            "binary": {"pie": False, "nx": True}
        }
        
        iam_res = mock_iam_scanner(config["iam"])
        self.assertEqual(len(iam_res), 1)
        self.assertIn("wildcard", iam_res[0].lower())
        
        web_res = mock_web_scanner(config["web"])
        self.assertEqual(len(web_res), 2)
        
        bin_res = mock_binary_scanner(config["binary"])
        self.assertEqual(len(bin_res), 1)
        self.assertIn("pie", bin_res[0].lower())

if __name__ == '__main__':
    unittest.main()
