"""The workload that all three tests run (cookbook: do_something.py)."""
import random


def do_something(count, out_list):
    """Append `count` random numbers to `out_list`."""
    for _ in range(count):
        out_list.append(random.random())
