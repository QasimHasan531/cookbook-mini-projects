"""Mini-project: processes share the work of describing a list of numbers.

Run:  mpiexec -n 4 python distributed_statistics.py
"""
import random

from mpi4py import MPI

COUNT = 100_000

comm = MPI.COMM_WORLD
rank = comm.Get_rank()
size = comm.Get_size()

# Process 0 makes the numbers and cuts them into one chunk per process
if rank == 0:
    numbers = [random.uniform(0, 100) for _ in range(COUNT)]
    chunks = [numbers[i::size] for i in range(size)]
else:
    chunks = None

chunk = comm.scatter(chunks, root=0)

# Each process works on its own chunk; reduce combines the partial results
total = comm.reduce(sum(chunk), op=MPI.SUM, root=0)
smallest = comm.reduce(min(chunk), op=MPI.MIN, root=0)
largest = comm.reduce(max(chunk), op=MPI.MAX, root=0)

# Everyone needs the mean to measure how far the numbers are from it
mean = comm.bcast(total / COUNT if rank == 0 else None, root=0)
squares = comm.reduce(sum((x - mean) ** 2 for x in chunk), op=MPI.SUM, root=0)

counts = comm.gather(len(chunk), root=0)

if rank == 0:
    print("Numbers per process:", counts)
    print("Mean               : %.3f" % mean)
    print("Minimum            : %.3f" % smallest)
    print("Maximum            : %.3f" % largest)
    print("Standard deviation : %.3f" % (squares / COUNT) ** 0.5)
