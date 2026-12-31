"""Recipe: Synchronization with a Condition. A shelf that holds 10 items."""
import logging
import threading
import time

LOG_FORMAT = "%(asctime)s %(threadName)-17s %(levelname)-8s %(message)s"

items = []
condition = threading.Condition()


class Consumer(threading.Thread):
    def __init__(self, scale, **kwargs):
        super().__init__(**kwargs)
        self.scale = scale

    def consume(self):
        with condition:
            # "while", not the book's "if": check again after waking up.
            while len(items) == 0:
                logging.info("no items to consume")
                condition.wait()  # releases the lock while waiting
            items.pop()
            logging.info("consumed 1 item")
            condition.notify()

    def run(self):
        for _ in range(20):
            time.sleep(2 * self.scale)  # slower than the producer
            self.consume()


class Producer(threading.Thread):
    def __init__(self, scale, **kwargs):
        super().__init__(**kwargs)
        self.scale = scale

    def produce(self):
        with condition:
            while len(items) == 10:
                logging.info("items produced {}. Stopped".format(len(items)))
                condition.wait()
            items.append(1)
            logging.info("total items {}".format(len(items)))
            condition.notify()

    def run(self):
        for _ in range(20):
            time.sleep(0.5 * self.scale)
            self.produce()


def main(scale=1.0):
    logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)
    producer = Producer(scale, name="Producer")
    consumer = Consumer(scale, name="Consumer")
    producer.start()
    consumer.start()
    producer.join()
    consumer.join()


if __name__ == "__main__":
    main()
