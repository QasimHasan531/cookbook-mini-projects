"""Recipe: Optimizing communication with a Cartesian (grid) topology.

Run:  mpiexec -n 4 python virtual_topology.py [--periodic]

--periodic joins the edges of the grid, turning the mesh into a torus.
"""
import sys

import numpy as np
from mpi4py import MPI

UP, DOWN, LEFT, RIGHT = 0, 1, 2, 3

if __name__ == "__main__":
    comm = MPI.COMM_WORLD
    periodic = "--periodic" in sys.argv

    # The largest near-square grid that fits the number of processes
    grid_rows = int(np.floor(np.sqrt(comm.size)))
    grid_column = comm.size // grid_rows

    if comm.rank == 0:
        print("Building a %d x %d grid topology:" % (grid_rows, grid_column))

    cartesian_communicator = comm.Create_cart(
        (grid_rows, grid_column), periods=(periodic, periodic), reorder=True)

    # Processes that do not fit in the grid get no communicator
    if cartesian_communicator != MPI.COMM_NULL:
        rank = cartesian_communicator.rank
        row, column = cartesian_communicator.Get_coords(rank)

        neighbour_processes = [0, 0, 0, 0]
        # Shift(direction, step): direction 0 is along rows, 1 along columns
        neighbour_processes[UP], neighbour_processes[DOWN] = \
            cartesian_communicator.Shift(0, 1)
        neighbour_processes[LEFT], neighbour_processes[RIGHT] = \
            cartesian_communicator.Shift(1, 1)

        # A negative value means there is no neighbour on that side
        print("Process = %s row = %s column = %s ----> "
              "UP = %s DOWN = %s LEFT = %s RIGHT = %s"
              % (rank, row, column,
                 neighbour_processes[UP], neighbour_processes[DOWN],
                 neighbour_processes[LEFT], neighbour_processes[RIGHT]))
