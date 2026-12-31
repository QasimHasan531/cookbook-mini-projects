"""Recipe: Synchronizing processes with a Barrier and a Lock."""
import multiprocessing
from datetime import datetime
from multiprocessing import Barrier, Lock, Process
from time import time


def test_with_barrier(synchronizer, serializer):
    name = multiprocessing.current_process().name
    synchronizer.wait()  # wait until 2 processes have arrived
    now = time()
    with serializer:     # one process prints at a time
        print("process %s ----> %s" % (name, datetime.fromtimestamp(now)))


def test_without_barrier():
    name = multiprocessing.current_process().name
    now = time()
    print("process %s ----> %s" % (name, datetime.fromtimestamp(now)))


if __name__ == "__main__":
    synchronizer = Barrier(2)  # number of processes the barrier waits for
    serializer = Lock()

    processes = [
        Process(name="p1 - test_with_barrier", target=test_with_barrier,
                args=(synchronizer, serializer)),
        Process(name="p2 - test_with_barrier", target=test_with_barrier,
                args=(synchronizer, serializer)),
        Process(name="p3 - test_without_barrier", target=test_without_barrier),
        Process(name="p4 - test_without_barrier", target=test_without_barrier),
    ]
    for p in processes:
        p.start()
    for p in processes:
        p.join()
