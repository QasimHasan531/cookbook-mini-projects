"""Recipe: Remote debugging with rpdb (pdb over a TCP connection).

Run this, then connect from another terminal:  telnet localhost 4444
"""
import threading

import rpdb

# Listens on 127.0.0.1 only, then waits here until a client connects
debugger = rpdb.Rpdb(port=4444)
debugger.set_trace()


def my_func(thread_number):
    print("my_func called by thread N {}".format(thread_number))


def main():
    threads = []
    for i in range(10):
        t = threading.Thread(target=my_func, args=(i,))
        threads.append(t)
        t.start()
        t.join()


if __name__ == "__main__":
    main()
