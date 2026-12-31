"""Recipe: Reduction. Arrays from all processes are added element by element.

Run:  mpiexec -n 10 python reduction.py
"""
import numpy
from mpi4py import MPI

comm = MPI.COMM_WORLD
size = comm.size
rank = comm.rank

array_size = 10
recvdata = numpy.zeros(array_size, dtype=int)
senddata = (rank + 1) * numpy.arange(array_size, dtype=int)
print(" process %s sending %s " % (rank, senddata))

# Only the root (process 0) receives the result
comm.Reduce(senddata, recvdata, root=0, op=MPI.SUM)
print("on task", rank, "after Reduce: data = ", recvdata)
