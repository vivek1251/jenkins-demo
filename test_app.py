
import unittest

class TestApplication(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(10 + 20, 50)

    def test_string(self):
        self.assertEqual("Jenkins".upper(), "JENKINS")

if __name__ == "__main__":
    unittest.main()
