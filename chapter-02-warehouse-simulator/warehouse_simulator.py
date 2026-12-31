"""Warehouse Simulator: run any of the Chapter 2 threading scenarios.

Usage:  python warehouse_simulator.py <scenario | all> [--fast]
"""
import sys

import current_thread
import thread_barrier
import thread_condition
import thread_definition
import thread_event
import thread_lock
import thread_queue
import thread_rlock
import thread_semaphore
import thread_subclass

SCENARIOS = {
    "define": (thread_definition, "workers report in"),
    "current": (current_thread, "each worker says its name"),
    "subclass": (thread_subclass, "workers with their own job lengths"),
    "lock": (thread_lock, "one loading dock"),
    "rlock": (thread_rlock, "adding to and removing from a box"),
    "semaphore": (thread_semaphore, "waiting for a delivery"),
    "condition": (thread_condition, "a shelf with room for 10"),
    "event": (thread_event, "a new-item bell"),
    "barrier": (thread_barrier, "three runners and a finish line"),
    "queue": (thread_queue, "a conveyor belt with three packers"),
}


def show_help():
    print(__doc__)
    for name, (_, description) in SCENARIOS.items():
        print(f"  {name:<10} {description}")


def main(arguments):
    scale = 0.1 if "--fast" in arguments else 1.0  # --fast: shorter waits
    names = [a for a in arguments if a != "--fast"]
    if len(names) != 1 or names[0] not in [*SCENARIOS, "all"]:
        show_help()
        return
    for name in (SCENARIOS if names[0] == "all" else names):
        module, description = SCENARIOS[name]
        print(f"\n=== {name}: {description} ===", flush=True)
        module.main(scale)


if __name__ == "__main__":
    main(sys.argv[1:])
