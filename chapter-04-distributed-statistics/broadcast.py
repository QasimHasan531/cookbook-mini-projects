"""Recipe: Broadcast. Process 0 sends the same value to everyone.

Run:  mpiexec -n 10 python broadcast.py
"""
from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.Get_rank()

if rank == 0:
    variable_to_share = 100
else:
    variable_to_share = None

# Every process calls bcast; root says who has the value
variable_to_share = comm.bcast(variable_to_share, root=0)
print("process = %d" % rank + " variable shared = %d " % variable_to_share)
