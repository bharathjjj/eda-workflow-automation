import unittest
from tool import summarize

class AutomationTests(unittest.TestCase):
    def row(self, run_id='a', status='pass', duration='2'):
        return dict(run_id=run_id, stage='check', status=status, duration_seconds=duration)
    def test_counts(self):
        result = summarize([self.row(), self.row('b', 'fail', '5')])
        self.assertEqual(result['check'], {'pass': 1, 'fail': 1, 'skip': 0, 'seconds': 7})
    def test_duplicate(self):
        with self.assertRaises(ValueError):
            summarize([self.row(), self.row()])
    def test_invalid(self):
        with self.assertRaises(ValueError):
            summarize([self.row(duration='nan')])
    def test_empty(self):
        with self.assertRaises(ValueError):
            summarize([])
