"""Recipe: Thread communication using a queue. One producer, three consumers."""
import random
import time
from queue import Queue
from threading import Thread


class Producer(Thread):
    def __init__(self, queue, scale):
        Thread.__init__(self)
        self.queue = queue
        self.scale = scale

    def run(self):
        for _ in range(5):
            item = random.randint(0, 256)
            self.queue.put(item)  # the queue does the locking for us
            print("Producer notify : item N°%d appended to queue by %s\n"
                  % (item, self.name), end="")
            time.sleep(1 * self.scale)


class Consumer(Thread):
    def __init__(self, queue):
        Thread.__init__(self)
        self.queue = queue

    def run(self):
        while True:
            item = self.queue.get()  # waits while the queue is empty
            if item is None:         # stop signal
                self.queue.task_done()
                break
            print("Consumer notify : %d popped from queue by %s\n"
                  % (item, self.name), end="")
            self.queue.task_done()


def main(scale=1.0):
    queue = Queue()
    producer = Producer(queue, scale)
    consumers = [Consumer(queue) for _ in range(3)]
    producer.start()
    for c in consumers:
        c.start()

    producer.join()
    # The book's consumers loop forever, so its program never ends.
    # One None per consumer lets each of them finish.
    for _ in consumers:
        queue.put(None)
    queue.join()  # every item has been marked with task_done()
    for c in consumers:
        c.join()


if __name__ == "__main__":
    main()
