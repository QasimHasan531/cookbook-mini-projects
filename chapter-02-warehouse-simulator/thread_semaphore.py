"""Recipe: Synchronization with a Semaphore. A consumer waits for a delivery."""
import logging
import random
import threading
import time

LOG_FORMAT = "%(asctime)s %(threadName)-17s %(levelname)-8s %(message)s"

# Starts at 0, so acquire() blocks until somebody calls release().
semaphore = threading.Semaphore(0)
item = 0


def consumer():
    logging.info("Consumer is waiting")
    semaphore.acquire()
    logging.info("Consumer notify: item number {}".format(item))


def producer(scale):
    global item
    time.sleep(3 * scale)
    item = random.randint(0, 1000)
    logging.info("Producer notify: item number {}".format(item))
    semaphore.release()


def main(scale=1.0):
    logging.basicConfig(level=logging.INFO, format=LOG_FORMAT)
    for _ in range(10):
        t1 = threading.Thread(target=consumer)
        t2 = threading.Thread(target=producer, args=(scale,))
        t1.start()
        t2.start()
        t1.join()
        t2.join()


if __name__ == "__main__":
    main()
