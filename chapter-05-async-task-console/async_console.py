"""Async Task Console: run any of the Chapter 5 demos.

Usage:  python async_console.py <demo | all>
"""
import os
import subprocess
import sys

# name: (script, description)
DEMOS = {
    "pool": ("concurrent_futures_pooling.py", "thread and process pools"),
    "loop": ("asyncio_event_loop.py", "three tasks on an event loop"),
    "states": ("asyncio_coroutine.py", "finite state machine"),
    "hello": ("hello_async.py", "async and await"),
    "tasks": ("asyncio_task_manipulation.py", "three tasks taking turns"),
    "futures": ("asyncio_and_futures.py", "results through futures"),
}


def show_help():
    print(__doc__)
    for name, (_, description) in DEMOS.items():
        print(f"  {name:<8} {description}")


def run(name):
    script, description = DEMOS[name]
    print(f"\n=== {name}: {description} ===", flush=True)
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), script)
    subprocess.run([sys.executable, path])


if __name__ == "__main__":
    if len(sys.argv) == 2 and sys.argv[1] in DEMOS:
        run(sys.argv[1])
    elif len(sys.argv) == 2 and sys.argv[1] == "all":
        for demo in DEMOS:
            run(demo)
    else:
        show_help()
