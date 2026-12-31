"""Recipe: Killing a process with terminate() and reading its exit code."""
import multiprocessing
import time


def foo():
    print("Starting function")
    for i in range(0, 10):
        print("-->%d\n" % i, end="")
        time.sleep(1)
    print("Finished function")


if __name__ == "__main__":
    p = multiprocessing.Process(target=foo)
    print("Process before execution:", p, p.is_alive())
    p.start()
    print("Process running:", p, p.is_alive())
    p.terminate()
    # terminate() only asks for the process to stop, so it can still look alive
    print("Process terminated:", p, p.is_alive())
    p.join()
    print("Process joined:", p, p.is_alive())
    # 0 = no error, > 0 = error, < 0 = killed by signal number -exitcode
    print("Process exit code:", p.exitcode)
