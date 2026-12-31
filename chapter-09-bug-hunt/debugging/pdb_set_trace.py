"""Recipe: Interacting with pdb by putting set_trace() in the code.

Run normally:  python pdb_set_trace.py
The program pauses before each print. Type c to continue or q to quit.
"""
import pdb


class Pdb_test(object):
    def __init__(self, parameter):
        self.counter = parameter

    def go(self):
        for j in range(self.counter):
            pdb.set_trace()  # the debugger starts here
            print("--->", j)
        return


if __name__ == "__main__":
    Pdb_test(10).go()
