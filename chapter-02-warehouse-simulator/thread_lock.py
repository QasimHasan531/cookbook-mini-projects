"""Recipe: Synchronization with a Lock. Only one worker may use the loading dock.

The position of release() changes everything, so both versions are shown.
"""
import os
import threading
import time
from random import randint

# One lock shared by every thread
thread_lock = threading.Lock()


class MyThreadClass(threading.Thread):
    def __init__(self, name, duration, release_early):
        super().__init__()
        self.name = name
        self.duration = duration
        self.release_early = release_early

    def run(self):
        thread_lock.acquire()
        print("---> " + self.name + " running, belonging to process ID "
              + str(os.getpid()) + "\n", end="")
        if self.release_early:
            # The lock protects only the message: the jobs overlap.
            thread_lock.release()
            time.sleep(self.duration)
            print("---> " + self.name + " over\n", end="")
        else:
            # The lock protects the whole job: the threads run one at a time.
            time.sleep(self.duration)
            print("---> " + self.name + " over\n", end="")
            thread_lock.release()


def run_workers(scale, release_early):
    start_time = time.time()
    threads = [MyThreadClass(f"Thread#{i}", randint(1, 10) * scale,
                             release_early)
               for i in range(1, 10)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    print("End")
    print("--- %s seconds ---" % (time.time() - start_time))


def main(scale=1.0):
    print("Lock released after the job:")
    run_workers(scale, release_early=False)
    print("\nLock released before the job:")
    run_workers(scale, release_early=True)


if __name__ == "__main__":
    main()
