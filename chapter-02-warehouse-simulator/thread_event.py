"""Recipe: Synchronization with an Event. The producer signals new items."""
import logging
import random
import threading
import time

LOG_FORMAT = "%(asctime)s %(threadName)-17s %(levelname)-8s %(message)s"

items = []
event = threading.Event()


class Consumer(threading.Thread):
    def run(self):
        while True:
            event.wait()    # sleep until the producer calls set()
            event.clear()   # reset first, then empty the list
            while items:
                item = items.pop(0)
                if item is None:  # the producer has finished
                    return
                logging.info("Consumer notify: {} popped by {}"
                             .format(item, self.name))


class Producer(threading.Thread):
    def __init__(self, scale, **kwargs):
        super().__init__(**kwargs)
        self.scale = scale

    def run(self):
        for _ in range(5):
            time.sleep(2 * self.scale)
            item = random.randint(0, 100)
            items.append(item)
            logging.info("Producer notify: item {} appended by {}"
                         .format(item, self.name))
            event.set()
        items.append(None)  # tells the consumer to stop
        event.set()


def main(scale=1.0):
    logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)
    t1 = Producer(scale, name="Producer")
    t2 = Consumer(name="Consumer")
    t1.start()
    t2.start()
    t1.join()
    t2.join()


if __name__ == "__main__":
    main()
