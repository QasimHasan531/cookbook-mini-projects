"""Recipe: Spawning a process. Six child processes, each counting up to its number."""
import multiprocessing


def myFunc(i):
    print("calling myFunc from process n°: %s" % i)
    for j in range(0, i):
        print("output from myFunc is :%s" % j)


# Child processes import this file again, so processes must only be created
# inside this block. Otherwise each child would start more children.
if __name__ == "__main__":
    for i in range(6):
        process = multiprocessing.Process(target=myFunc, args=(i,))
        process.start()
        process.join()  # wait for this child before starting the next
