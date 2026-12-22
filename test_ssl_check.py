import unittest
from datetime import datetime, timezone
from ssl_check import expiry_report

class ExpiryTests(unittest.TestCase):
    def test_days(self):
        result = expiry_report("Jan 11 00:00:00 2030 GMT", datetime(2030,1,1,tzinfo=timezone.utc))
        self.assertEqual(result["days_remaining"],10)
