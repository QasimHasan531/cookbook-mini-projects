"""Recipe: Debugging with Winpdb Reborn. A threaded program to step through.

Run under the debugger:  python -m winpdb winpdb_reborn_code_example.py
"""
import os
import time
from random import randint
from threading import Thread


class MyThreadClass(Thread):
    def __init__(self, name, duration):
        Thread.__init__(self)
        self.name = name
        self.duration = duration

    def run(self):
        print("---> " + self.name + " running, belonging to process ID "
              + str(os.getpid()) + "\n")
        time.sleep(self.duration)
        print("---> " + self.name + " over\n")


def main():
    start_time = time.time()

    # Thread creation
    thread1 = MyThreadClass("Thread#1 ", randint(1, 10))
    thread2 = MyThreadClass("Thread#2 ", randint(1, 10))
    thread3 = MyThreadClass("Thread#3 ", randint(1, 10))

    # Thread running
    thread1.start()
    thread2.start()
    thread3.start()

    # Thread joining
    thread1.join()
    thread2.join()
    thread3.join()

    print("End")
    print("--- %s seconds ---" % (time.time() - start_time))


if __name__ == "__main__":
    main()
