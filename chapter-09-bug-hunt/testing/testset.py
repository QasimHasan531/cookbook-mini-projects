"""Recipe: Testing with nose. A test class that does not use unittest.TestCase.

nose does not work on current Python versions. pytest collects the same tests:
    python -m pytest -v testset.py
"""


def eq_(first, second):
    """Stand-in for nose.tools.eq_: check that two values are equal."""
    assert first == second, "%r != %r" % (first, second)


class TestSuite:
    def test_mult(self):
        eq_(2 * 2, 4)

    def ignored(self):
        # Not collected: its name does not start with "test"
        eq_(2 * 2, 3)


if __name__ == "__main__":
    TestSuite().test_mult()
    print("test_mult passed")
