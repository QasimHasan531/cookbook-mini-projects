"""Recipe: Defining a thread. Ten workers each report their number."""
import threading


def my_func(thread_number):
    print("my_func called by thread N°{}\n".format(thread_number), end="")


def main(scale=1.0):  # nothing here sleeps, so scale is not used
    threads = []
    for i in range(10):
        t = threading.Thread(target=my_func, args=(i,))
        threads.append(t)
        t.start()
        # Joining inside the loop, as the book does, waits for each thread
        # before starting the next one. The output is ordered, but the threads
        # never run at the same time. The other scenarios start all, then join.
        t.join()


if __name__ == "__main__":
    main()
