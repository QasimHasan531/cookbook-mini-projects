"""Recipe: asyncio and futures. Two results are delivered through futures.

Usage:  python asyncio_and_futures.py [num1 num2] [--swap]

--swap exchanges the two waiting times, so the factorial finishes first.
"""
import asyncio
import sys


async def first_coroutine(future, num, delay):
    """Sum of the first num integers."""
    count = 0
    for i in range(1, num + 1):
        count += i
    await asyncio.sleep(delay)
    future.set_result("First coroutine (sum of N integers) result = %s"
                      % count)


async def second_coroutine(future, num, delay):
    """Factorial of num."""
    count = 1
    for i in range(2, num + 1):
        count *= i
    await asyncio.sleep(delay)
    future.set_result("Second coroutine (factorial) result = %s" % count)


def got_result(future):
    print(future.result())


async def main(num1, num2, swap):
    loop = asyncio.get_running_loop()
    # A future is a placeholder for a result that is not ready yet
    future1 = loop.create_future()
    future2 = loop.create_future()
    # The callback runs when the future receives its result
    future1.add_done_callback(got_result)
    future2.add_done_callback(got_result)

    delay1, delay2 = (2, 1) if swap else (1, 2)
    tasks = [
        asyncio.create_task(first_coroutine(future1, num1, delay1)),
        asyncio.create_task(second_coroutine(future2, num2, delay2)),
    ]
    await asyncio.wait(tasks)


if __name__ == "__main__":
    numbers = [int(a) for a in sys.argv[1:] if a != "--swap"]
    num1, num2 = numbers if len(numbers) == 2 else (5, 5)
    asyncio.run(main(num1, num2, "--swap" in sys.argv))
