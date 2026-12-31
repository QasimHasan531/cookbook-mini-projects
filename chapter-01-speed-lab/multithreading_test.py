"""Do the same work with threads (cookbook: multithreading_test.py)."""
import sys
import threading
import time

from do_something import do_something

SIZE = 10_000_000
THREADS = 10


def run(size=SIZE, threads=THREADS):
    """Return the seconds needed to do the work with `threads` threads."""
    start_time = time.perf_counter()
    jobs = []
    for _ in range(threads):
        out_list = []
        # Pass the function and its arguments separately. The book writes
        # target=list_append(size, out_list), which calls the function right
        # here, in the main thread, before any thread has started.
        thread = threading.Thread(target=do_something, args=(size, out_list))
        jobs.append(thread)

    for job in jobs:
        job.start()
    for job in jobs:
        job.join()  # wait until this thread has finished
    return time.perf_counter() - start_time


if __name__ == "__main__":
    size = int(sys.argv[1]) if len(sys.argv) > 1 else SIZE
    elapsed = run(size)
    print("List processing complete.")
    print("multithreading time=", elapsed)
