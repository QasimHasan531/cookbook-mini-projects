"""Recipe: concurrent.futures. Sequential vs thread pool vs process pool.

Usage:  python concurrent_futures_pooling.py [count]
"""
import concurrent.futures
import sys
import time

COUNT = 100_000_000  # how far each task counts (the book's value)

number_list = list(range(1, 11))


def count(number, limit):
    """Waste some CPU time, then return limit * number."""
    i = 0
    for i in range(0, limit):
        i += 1
    return i * number


def evaluate(item, limit):
    result_item = count(item, limit)
    print("Item %s, result %s\n" % (item, result_item), end="")


def run_pool(executor_class, limit):
    """Submit all ten items to a pool of five workers and time them."""
    start_time = time.perf_counter()
    # Leaving the "with" block waits for all submitted tasks to finish
    with executor_class(max_workers=5) as executor:
        futures = [executor.submit(evaluate, item, limit)
                   for item in number_list]
    for future in futures:
        future.result()  # raises the error if a task failed
    return time.perf_counter() - start_time


if __name__ == "__main__":
    # The limit is passed to each task because new processes do not see
    # variables changed here.
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else COUNT

    start_time = time.perf_counter()
    for item in number_list:
        evaluate(item, limit)
    print("Sequential Execution in %s seconds"
          % (time.perf_counter() - start_time))

    print("Thread Pool Execution in %s seconds"
          % run_pool(concurrent.futures.ThreadPoolExecutor, limit))

    print("Process Pool Execution in %s seconds"
          % run_pool(concurrent.futures.ProcessPoolExecutor, limit))
