"""Recipe: unittest. Checking that code raises an exception."""
import unittest


def raises_error(*args, **kwds):
    print(args, kwds)
    raise ValueError("Invalid value: " + str(args) + str(kwds))


class ExceptionTest(unittest.TestCase):
    def testTrapLocally(self):
        # The long way: catch the exception yourself
        try:
            raises_error("a", b="c")
        except ValueError:
            pass
        else:
            self.fail("Did not see ValueError")

    def testAssertRaises(self):
        # The short way: unittest does the catching
        self.assertRaises(ValueError, raises_error, "a", b="c")


if __name__ == "__main__":
    unittest.main()
