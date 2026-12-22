import unittest
from summary import summarize
class SummaryTests(unittest.TestCase):
    def test_observed(self):
        self.assertEqual(summarize([{"url":"a","ok":True},{"url":"a","ok":False}])["a"]["observed_success_percent"],50)
    def test_empty(self):
        self.assertEqual(summarize([]),{})
