"""Recipe: Point-to-point communication with send() and recv().

Process 0 sends a number to process 4; process 1 sends a string to process 8.

Run:  mpiexec -n 9 python point_to_point.py
"""
import sys

from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.rank

if comm.size < 9:
    if rank == 0:
        print("This example needs at least 9 processes.")
    sys.exit()

print("my rank is : ", rank)

if rank == 0:
    data = 10000000
    destination_process = 4
    comm.send(data, dest=destination_process)
    print("sending data %s " % data + "to process %d" % destination_process)

if rank == 1:
    data = "hello"
    destination_process = 8
    comm.send(data, dest=destination_process)
    print("sending data %s :" % data + "to process %d" % destination_process)

if rank == 4:
    data = comm.recv(source=0)  # waits until the message arrives
    print("data received is = %s" % data)

if rank == 8:
    data1 = comm.recv(source=1)
    print("data1 received is = %s" % data1)
