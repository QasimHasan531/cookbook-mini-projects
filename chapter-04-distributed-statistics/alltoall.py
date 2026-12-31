"""Recipe: Alltoall. Every process sends one number to every process.

Run:  mpiexec -n 5 python alltoall.py
"""
import numpy
from mpi4py import MPI

comm = MPI.COMM_WORLD
size = comm.Get_size()
rank = comm.Get_rank()

senddata = (rank + 1) * numpy.arange(size, dtype=int)
recvdata = numpy.empty(size, dtype=int)

# Element j of senddata goes to process j. The capital A version of the method
# works directly on NumPy arrays.
comm.Alltoall(senddata, recvdata)
print(" process %s sending %s receiving %s" % (rank, senddata, recvdata))
