"""Recipe: Running processes in the background (daemon processes).

Usage:  python run_background_processes.py [--no-daemon]

A daemon process is stopped as soon as the main program ends. Compare the
output with and without --no-daemon.
"""
import multiprocessing
import sys
import time


def foo():
    name = multiprocessing.current_process().name
    print("Starting %s \n" % name, end="")
    if name == "background_process":
        for i in range(0, 5):
            print("---> %d \n" % i, end="")
    else:
        for i in range(5, 10):
            print("---> %d \n" % i, end="")
    time.sleep(1)
    print("Exiting %s \n" % name, end="")


if __name__ == "__main__":
    background_process = multiprocessing.Process(name="background_process",
                                                 target=foo)
    background_process.daemon = "--no-daemon" not in sys.argv

    no_background_process = multiprocessing.Process(
        name="NO_background_process", target=foo)
    no_background_process.daemon = False

    background_process.start()
    no_background_process.start()
    # No join() on purpose: we want to see what happens when the main
    # program reaches its end.
