"""Recipe: Avoiding deadlock. Processes 1 and 5 exchange one message each.

Run:  mpiexec -n 6 python deadlock_problems.py [safe | sendrecv | deadlock]

  safe      one process sends first while the other receives first (default)
  sendrecv  MPI handles both directions in one call
  deadlock  both receive first, so both wait forever (stop with Ctrl+C)
"""
import sys

from mpi4py import MPI

comm = MPI.COMM_WORLD
rank = comm.rank
mode = sys.argv[1] if len(sys.argv) > 1 else "safe"

if comm.size < 6 or mode not in ("safe", "sendrecv", "deadlock"):
    if rank == 0:
        print(__doc__)
    sys.exit()

# flush=True shows the line even if the program then gets stuck
print("my rank is %i" % rank, flush=True)

if rank in (1, 5):
    data_send = "a" if rank == 1 else "b"
    other = 5 if rank == 1 else 1

    if mode == "sendrecv":
        data_received = comm.sendrecv(data_send, dest=other, source=other)
    elif mode == "safe" and rank == 1:
        comm.send(data_send, dest=other)
        data_received = comm.recv(source=other)
    elif mode == "safe":
        data_received = comm.recv(source=other)
        comm.send(data_send, dest=other)
    else:
        # Deadlock: each waits for a message the other has not sent yet.
        data_received = comm.recv(source=other)
        comm.send(data_send, dest=other)

    print("sending data %s to process %d" % (data_send, other))
    print("data received is = %s" % data_received)
