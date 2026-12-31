"""Recipe: Determining the current thread. Each thread prints its own name."""
import threading
import time


def report(scale):
    name = threading.current_thread().name
    print(name + "--> starting\n", end="")
    time.sleep(2 * scale)
    print(name + "--> exiting\n", end="")


# Three separate functions, as in the book, sharing the same body.
def function_A(scale):
    report(scale)


def function_B(scale):
    report(scale)


def function_C(scale):
    report(scale)


def main(scale=1.0):
    threads = [threading.Thread(name=f.__name__, target=f, args=(scale,))
               for f in (function_A, function_B, function_C)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()


if __name__ == "__main__":
    main()
