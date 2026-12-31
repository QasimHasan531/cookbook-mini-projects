"""Do the same work with processes (cookbook: multiprocessing_test.py)."""
import multiprocessing
import sys
import time

from do_something import do_something

SIZE = 10_000_000
PROCS = 10


def run(size=SIZE, procs=PROCS):
    """Return the seconds needed to do the work with `procs` processes."""
    start_time = time.perf_counter()
    jobs = []
    for _ in range(procs):
        # Each process gets its own copy of this list. Processes do not share
        # memory, so the list here in the parent stays empty.
        out_list = []
        process = multiprocessing.Process(target=do_something,
                                          args=(size, out_list))
        jobs.append(process)

    for job in jobs:
        job.start()
    for job in jobs:
        job.join()
        if job.exitcode != 0:  # for example, the computer ran out of memory
            raise RuntimeError(f"{job.name} failed (exit code {job.exitcode})")
    return time.perf_counter() - start_time


# This guard is required: on Windows every new process imports this file again.
if __name__ == "__main__":
    size = int(sys.argv[1]) if len(sys.argv) > 1 else SIZE
    elapsed = run(size)
    print("List processing complete.")
    print("multiprocesses time=", elapsed)
