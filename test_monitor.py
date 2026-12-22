import unittest
from monitor import check
class Tests(unittest.TestCase):
    def test_invalid(self):
        with self.assertRaises(ValueError):
            check("file:///etc/passwd")
