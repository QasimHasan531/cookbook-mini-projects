"""Run any Chapter 4 example with a suitable number of processes.

Usage:  python mpi_lab.py <example | all>
"""
import os
import shutil
import subprocess
import sys

# name: (script, number of processes, extra arguments)
EXAMPLES = {
    "hello": ("hello_world_mpi.py", 5, []),
    "p2p": ("point_to_point.py", 9, []),
    "safe": ("deadlock_problems.py", 6, ["safe"]),
    "sendrecv": ("deadlock_problems.py", 6, ["sendrecv"]),
    "deadlock": ("deadlock_problems.py", 6, ["deadlock"]),
    "broadcast": ("broadcast.py", 10, []),
    "scatter": ("scatter.py", 10, []),
    "gather": ("gather.py", 5, []),
    "alltoall": ("alltoall.py", 5, []),
    "reduce": ("reduction.py", 10, []),
    "mesh": ("virtual_topology.py", 4, []),
    "torus": ("virtual_topology.py", 4, ["--periodic"]),
    "stats": ("distributed_statistics.py", 4, []),
}


def run(name):
    script, processes, extra = EXAMPLES[name]
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), script)
    print(f"\n=== {name}: {processes} processes ===", flush=True)
    subprocess.run(["mpiexec", "-n", str(processes), sys.executable, path,
                    *extra])


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in [*EXAMPLES, "all"]:
        print(__doc__)
        print("Examples:", ", ".join(EXAMPLES))
    elif shutil.which("mpiexec") is None:
        print("mpiexec was not found. Install an MPI runtime (see README.md).")
    elif sys.argv[1] == "all":
        for example in EXAMPLES:
            if example != "deadlock":  # it never finishes, on purpose
                run(example)
    else:
        run(sys.argv[1])
