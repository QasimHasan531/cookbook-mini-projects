"""Recipe: unittest. The three possible outcomes of a test.

One test fails and one raises an error ON PURPOSE.
"""
import unittest


class OutcomesTest(unittest.TestCase):
    def testPass(self):
        return  # OK: no exception

    def testFail(self):
        self.assertFalse(True)  # FAIL: raises AssertionError

    def testError(self):
        raise RuntimeError("test error!")  # ERROR: any other exception


if __name__ == "__main__":
    unittest.main()
