"""Recipe: unittest. Adding a message to a failure. This test fails ON PURPOSE."""
import unittest


class FailureMessageTest(unittest.TestCase):
    def testFail(self):
        self.assertFalse(True, "The failure message goes here")


if __name__ == "__main__":
    unittest.main()
