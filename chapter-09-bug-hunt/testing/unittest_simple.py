"""Recipe: unittest. The smallest possible test case."""
import unittest


class SimpleUnitTest(unittest.TestCase):
    def test(self):
        self.assertTrue(True)


if __name__ == "__main__":
    unittest.main()
