"""Recipe: Spawning a process, with the target function imported from another file."""
import multiprocessing

from my_func import myFunc

if __name__ == "__main__":
    for i in range(6):
        process = multiprocessing.Process(target=myFunc, args=(i,))
        process.start()
        process.join()
