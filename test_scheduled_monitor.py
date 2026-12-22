import unittest
from unittest.mock import patch
from scheduled_monitor import alerts,run
class ScheduleTests(unittest.TestCase):
    def test_alert(self):
        self.assertEqual(len(alerts([{"url":"a","ok":True},{"url":"b","status":503,"ok":False}])),1)
    @patch("scheduled_monitor.time.sleep")
    @patch("scheduled_monitor.record",return_value=[])
    def test_cycles(self,record,sleep):
        run(["https://example.com"],"test.jsonl",60,2)
        self.assertEqual(record.call_count,2)
        sleep.assert_called_once_with(60)
