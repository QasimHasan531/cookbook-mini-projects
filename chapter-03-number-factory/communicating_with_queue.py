"""Recipe: Using a queue to exchange data (producer and consumer)."""
import multiprocessing
import random
import time


class Producer(multiprocessing.Process):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue

    def run(self):
        for _ in range(10):
            item = random.randint(0, 256)
            self.queue.put(item)
            print("Process Producer : item %d appended to queue %s\n"
                  % (item, self.name), end="")
            time.sleep(1)
            # qsize() works on Windows and Linux, but not on macOS
            print("The size of queue is %s\n" % self.queue.qsize(), end="")
        self.queue.put(None)  # tells the consumer that there is nothing more


class Consumer(multiprocessing.Process):
    def __init__(self, queue):
        super().__init__()
        self.queue = queue

    def run(self):
        while True:
            time.sleep(2)  # slower than the producer, so the queue grows
            item = self.queue.get()  # waits while the queue is empty
            if item is None:
                print("no more items")
                break
            print("Process Consumer : item %d popped from by %s \n"
                  % (item, self.name), end="")
            time.sleep(1)


if __name__ == "__main__":
    queue = multiprocessing.Queue()
    process_producer = Producer(queue)
    process_consumer = Consumer(queue)
    process_producer.start()
    process_consumer.start()
    process_producer.join()
    process_consumer.join()
