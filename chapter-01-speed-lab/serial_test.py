"""Run do_something several times, one after another (cookbook: serial_test.py)."""
import sys
import time

from do_something import do_something

SIZE = 10_000_000  # numbers built by each run (the book's value)
RUNS = 10          # how many times the work is done


def run(size=SIZE, runs=RUNS):
    """Return the seconds needed to do the work serially."""
    start_time = time.perf_counter()
    for _ in range(runs):
        out_list = []
        do_something(size, out_list)
    return time.perf_counter() - start_time


if __name__ == "__main__":
    size = int(sys.argv[1]) if len(sys.argv) > 1 else SIZE
    elapsed = run(size)
    print("List processing complete.")
    print("serial time=", elapsed)
