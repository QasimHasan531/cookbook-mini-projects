"""Recipe: Synchronization with an RLock. Items go in and out of a shared box."""
import random
import threading
import time


class Box:
    def __init__(self):
        # An RLock can be taken again by the thread that already holds it.
        self.lock = threading.RLock()
        self.total_items = 0

    def execute(self, value):
        with self.lock:
            self.total_items += value

    def add(self):
        with self.lock:      # first acquire
            self.execute(1)  # second acquire: a plain Lock would deadlock here

    def remove(self):
        with self.lock:
            self.execute(-1)


def adder(box, items, scale):
    print("N° {} items to ADD\n".format(items), end="")
    while items:
        box.add()
        time.sleep(1 * scale)
        items -= 1
        print("ADDED one item -->{} item to ADD\n".format(items), end="")


def remover(box, items, scale):
    print("N° {} items to REMOVE\n".format(items), end="")
    while items:
        box.remove()
        time.sleep(1 * scale)
        items -= 1
        print("REMOVED one item -->{} item to REMOVE\n".format(items), end="")


def main(scale=1.0):
    box = Box()
    t1 = threading.Thread(target=adder,
                          args=(box, random.randint(10, 20), scale))
    t2 = threading.Thread(target=remover,
                          args=(box, random.randint(1, 10), scale))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print("Items left in the box:", box.total_items)


if __name__ == "__main__":
    main()
