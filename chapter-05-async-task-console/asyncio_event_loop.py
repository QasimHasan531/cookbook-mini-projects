"""Recipe: Managing the event loop. Tasks A, B and C call each other in turn.

Usage:  python asyncio_event_loop.py [seconds]
"""
import asyncio
import random
import sys
import time

DURATION = 60  # how long the loop keeps scheduling new tasks

# These are ordinary functions that the event loop calls one at a time.
# time.sleep() stands for work: while it runs, the loop can do nothing else.


def task_A(end_time, loop):
    print("task_A called", flush=True)
    time.sleep(random.randint(0, 5))
    if (loop.time() + 1.0) < end_time:
        loop.call_later(1, task_B, end_time, loop)  # run B in 1 second
    else:
        loop.stop()


def task_B(end_time, loop):
    print("task_B called", flush=True)
    time.sleep(random.randint(3, 7))
    if (loop.time() + 1.0) < end_time:
        loop.call_later(1, task_C, end_time, loop)
    else:
        loop.stop()


def task_C(end_time, loop):
    print("task_C called", flush=True)
    time.sleep(random.randint(5, 10))
    if (loop.time() + 1.0) < end_time:
        loop.call_later(1, task_A, end_time, loop)
    else:
        loop.stop()


if __name__ == "__main__":
    duration = int(sys.argv[1]) if len(sys.argv) > 1 else DURATION

    loop = asyncio.new_event_loop()
    end_loop = loop.time() + duration
    loop.call_soon(task_A, end_loop, loop)  # first task, as soon as possible
    loop.run_forever()                      # until loop.stop() is called
    loop.close()
