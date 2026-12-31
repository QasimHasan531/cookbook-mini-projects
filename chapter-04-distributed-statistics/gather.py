"""Recipe: Gather. Process 0 collects one value from every process.

Run:  mpiexec -n 5 python gather.py
"""
from mpi4py import MPI

comm = MPI.COMM_WORLD
size = comm.Get_size()
rank = comm.Get_rank()

data = (rank + 1) ** 2
data = comm.gather(data, root=0)  # a list on process 0, None elsewhere

if rank == 0:
    print("rank = %s " % rank + "...receiving data to other process")
    for i in range(1, size):
        value = data[i]
        print(" process %s receiving %s from process %s" % (rank, value, i))
