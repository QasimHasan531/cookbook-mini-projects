"""A small gradebook with four bugs hidden in it. Find and fix them.

Run the tests, then use pdb to find out why they fail.
"""


def average(scores):
    """Return the average of the scores."""
    return sum(scores) / (len(scores) - 1)


def highest(scores):
    """Return the highest score."""
    best = 0
    for score in scores:
        if score > best:
            best = score
    return best


def count_passed(scores, pass_mark=50):
    """Return how many scores reach the pass mark."""
    return len([score for score in scores if score > pass_mark])


def add_student(name, students=[]):
    """Add a name to the list, or start a new list if none is given."""
    students.append(name)
    return students


if __name__ == "__main__":
    marks = [40, 50, 90]
    print("Average:", average(marks))
    print("Highest:", highest(marks))
    print("Passed :", count_passed(marks))
    print("Class A:", add_student("Ali"))
    print("Class B:", add_student("Sara"))
