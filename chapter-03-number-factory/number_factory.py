"""Number Factory: run any of the Chapter 3 process scenarios.

Usage:  python number_factory.py <scenario | all>
"""
import os
import subprocess
import sys

# name: (script, extra arguments, description)
SCENARIOS = {
    "spawn": ("spawning_processes.py", [], "start child processes"),
    "namespace": ("spawning_processes_namespace.py", [],
                  "target imported from another file"),
    "name": ("naming_processes.py", [], "named and default-named processes"),
    "daemon": ("run_background_processes.py", [], "with a daemon process"),
    "nodaemon": ("run_background_processes.py", ["--no-daemon"],
                 "without a daemon process"),
    "kill": ("killing_processes.py", [], "terminate a process"),
    "subclass": ("process_in_subclass.py", [], "Process subclass"),
    "queue": ("communicating_with_queue.py", [], "producer and consumer"),
    "pipe": ("communicating_with_pipe.py", [], "two-stage squaring line"),
    "barrier": ("processes_barrier.py", [], "wait for each other"),
    "pool": ("process_pool.py", [], "share work between workers"),
}


def show_help():
    print(__doc__)
    for name, (_, _, description) in SCENARIOS.items():
        print(f"  {name:<10} {description}")


def run(name):
    script, extra, description = SCENARIOS[name]
    print(f"\n=== {name}: {description} ===", flush=True)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), script)
    # Each scenario runs as its own program, so that process names and daemon
    # behaviour are the same as when the file is run directly.
    subprocess.run([sys.executable, path, *extra])


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] in SCENARIOS:
        run(sys.argv[1])
    elif len(sys.argv) == 2 and sys.argv[1] == "all":
        for scenario in SCENARIOS:
            run(scenario)
    else:
        show_help()
