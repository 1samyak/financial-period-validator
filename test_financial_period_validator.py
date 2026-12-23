import unittest
from financial_period_validator import audit

class AuditTests(unittest.TestCase):
    def test_matching(self):
        result = audit({'periods': [{'company': 'SYN', 'scope': 'consolidated', 'kind': 'quarter', 'start': '2025-01-01', 'end': '2025-03-31'}, {'company': 'SYN', 'scope': 'consolidated', 'kind': 'quarter', 'start': '2026-01-01', 'end': '2026-03-31'}], 'comparison_pairs': [[0, 1]]})
        self.assertEqual(result["issues"], [])
    def test_overlap(self):
        result = audit({'periods': [{'company': 'SYN', 'scope': 'consolidated', 'kind': 'quarter', 'start': '2025-01-01', 'end': '2025-03-31'}, {'company': 'SYN', 'scope': 'consolidated', 'kind': 'quarter', 'start': '2025-03-31', 'end': '2025-06-30'}]})
        self.assertEqual(result["issues"][0]["type"], 'overlapping_periods')
    def test_different_kind(self):
        result = audit({'periods': [{'company': 'SYN', 'scope': 'consolidated', 'kind': 'quarter', 'start': '2025-01-01', 'end': '2025-03-31'}, {'company': 'SYN', 'scope': 'consolidated', 'kind': 'year', 'start': '2025-01-01', 'end': '2025-12-31'}]})
        self.assertEqual(result["issues"], [])
    def test_scope(self):
        result = audit({'periods': [{'company': 'SYN', 'scope': 'consolidated', 'kind': 'quarter', 'start': '2025-01-01', 'end': '2025-03-31'}, {'company': 'SYN', 'scope': 'standalone', 'kind': 'quarter', 'start': '2026-01-01', 'end': '2026-03-31'}], 'comparison_pairs': [[0, 1]]})
        self.assertEqual(result["issues"][0]["type"], 'comparison_key_mismatch')
    def test_duration(self):
        result = audit({'periods': [{'company': 'SYN', 'scope': 'consolidated', 'kind': 'quarter', 'start': '2025-01-01', 'end': '2025-01-31'}, {'company': 'SYN', 'scope': 'consolidated', 'kind': 'quarter', 'start': '2026-01-01', 'end': '2026-03-31'}], 'comparison_pairs': [[0, 1]]})
        self.assertEqual(result["issues"][0]["type"], 'duration_mismatch')
    def test_backward(self):
        with self.assertRaises((ValueError, KeyError, TypeError)):
            audit({'periods': [{'company': 'SYN', 'scope': 'consolidated', 'kind': 'quarter', 'start': '2025-02-01', 'end': '2025-01-01'}]})
    def test_bad_index(self):
        with self.assertRaises((ValueError, KeyError, TypeError)):
            audit({'periods': [{'company': 'SYN', 'scope': 'consolidated', 'kind': 'quarter', 'start': '2025-01-01', 'end': '2025-03-31'}], 'comparison_pairs': [[0, 2]]})

if __name__ == "__main__":
    unittest.main()
