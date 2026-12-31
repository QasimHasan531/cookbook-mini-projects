"""Recipe: Defining a thread subclass. Nine workers with different job lengths."""
import os
import time
from random import randint
from threading import Thread


class MyThreadClass(Thread):
    def __init__(self, name, duration):
        Thread.__init__(self)
        self.name = name
        self.duration = duration

    def run(self):  # start() runs this method in the new thread
        print("---> " + self.name + " running, belonging to process ID "
              + str(os.getpid()) + "\n", end="")
        time.sleep(self.duration)
        print("---> " + self.name + " over\n", end="")


def main(scale=1.0):
    start_time = time.time()
    threads = [MyThreadClass(f"Thread#{i}", randint(1, 10) * scale)
               for i in range(1, 10)]
    for t in threads:
        t.start()  # does not block
    for t in threads:
        t.join()   # blocks until that thread has finished
    print("End")
    print("--- %s seconds ---" % (time.time() - start_time))


if __name__ == "__main__":
    main()
