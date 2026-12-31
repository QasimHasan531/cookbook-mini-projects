"""Recipe: Scatter. Process 0 gives each process one element of a list.

The list has 10 elements, so exactly 10 processes are needed.

Run:  mpiexec -n 10 python scatter.py
"""
import sys

from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

if comm.Get_size() != 10:
    if rank == 0:
        print("This example needs exactly 10 processes.")
    sys.exit()

if rank == 0:
    array_to_share = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
else:
    array_to_share = None

recvbuf = comm.scatter(array_to_share, root=0)
print("process = %d" % rank + " recvbuf = %d " % recvbuf)
