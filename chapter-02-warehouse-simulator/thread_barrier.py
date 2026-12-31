"""Recipe: Synchronization with a Barrier. Three runners meet at a finish line."""
from random import randrange
from threading import Barrier, Thread
from time import ctime, sleep

num_runners = 3
# wait() blocks until num_runners threads have called it.
finish_line = Barrier(num_runners)


def runner(runners, scale):
    name = runners.pop()
    sleep(randrange(2, 5) * scale)
    print("%s reached the barrier at: %s\n" % (name, ctime()), end="")
    finish_line.wait()


def main(scale=1.0):
    runners = ["Huey", "Dewey", "Louie"]
    threads = []
    print("START RACE!!!!")
    for _ in range(num_runners):
        threads.append(Thread(target=runner, args=(runners, scale)))
        threads[-1].start()
    for thread in threads:
        thread.join()
    print("Race over!")


if __name__ == "__main__":
    main()
