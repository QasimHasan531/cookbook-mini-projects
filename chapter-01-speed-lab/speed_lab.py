"""Speed Lab: compare serial, thread and process versions of the same work.

Usage:  python speed_lab.py [size]
"""
import os
import sys

import multiprocessing_test
import multithreading_test
import serial_test
from metrics import amdahl, efficiency, gustafson, speedup

WORKERS = 10
DEFAULT_SIZE = 10_000_000


def main():
    size = int(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_SIZE
    cpus = os.cpu_count() or 1
    # No more workers than this can really run at the same moment.
    processors = min(WORKERS, cpus)

    print(f"{WORKERS} runs of {size:,} numbers, {cpus} logical CPUs\n")

    serial_time = serial_test.run(size, WORKERS)
    results = [
        ("serial", serial_time),
        ("threads", multithreading_test.run(size, WORKERS)),
        ("processes", multiprocessing_test.run(size, WORKERS)),
    ]

    print(f"{'version':<10} {'seconds':>8} {'speedup':>8} {'efficiency':>11}")
    for name, seconds in results:
        s = speedup(serial_time, seconds)
        p = 1 if name == "serial" else processors
        print(f"{name:<10} {seconds:>8.2f} {s:>8.2f} {efficiency(s, p):>11.2f}")

    print("\nTheory, for a program that is 90% parallel (10% serial):")
    print(f"{'processors':>10} {'Amdahl':>8} {'Gustafson':>10}")
    for n in (1, 2, 4, 8, 16, 1000):
        print(f"{n:>10} {amdahl(0.9, n):>8.2f} {gustafson(0.1, n):>10.2f}")


if __name__ == "__main__":
    main()
