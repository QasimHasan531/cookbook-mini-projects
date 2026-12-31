"""Recipe: Using mpi4py. Every process prints its rank.

Run:  mpiexec -n 5 python hello_world_mpi.py
"""
from mpi4py import MPI

comm = MPI.COMM_WORLD   # the communicator that contains every process
rank = comm.Get_rank()  # this process's number: 0 to size - 1
print("hello world from process ", rank)
