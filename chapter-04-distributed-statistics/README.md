# Chapter 4: Message Passing

Mini-project: **Distributed Statistics**

> This code has not been run or tested yet. The expected output below comes from
> the cookbook and from reading the code.

## Project objective

Learn how separate processes cooperate by sending messages with MPI, then use
those tools to calculate statistics together.

## Concepts covered

MPI (Message Passing Interface) is a standard for communication between
processes that do not share memory. `mpiexec -n N` starts N copies of the same
program (SPMD: single program, multiple data). Each copy has a **rank**, which
it uses to decide what to do. A **communicator** is a group of processes;
`COMM_WORLD` contains them all.

| Tool | What it does |
|------|--------------|
| `send`, `recv` | point-to-point messages; `recv` waits for the message |
| `sendrecv` | send and receive in one call, which avoids deadlock |
| `bcast` | one process sends the same data to all |
| `scatter` | one process sends a different piece to each |
| `gather` | one process collects a piece from each |
| `Alltoall` | every process sends a piece to every other |
| `Reduce` | combine values with `SUM`, `MAX`, `MIN`, `PROD` and others |
| `Create_cart`, `Shift` | arrange processes in a grid and find neighbours |

Lowercase methods (`send`, `scatter`) work with any Python object. Capitalized
methods (`Alltoall`, `Reduce`) work with buffers such as NumPy arrays.

## Cookbook code snippets implemented

| Recipe | File | Menu name |
|--------|------|-----------|
| Using mpi4py | `hello_world_mpi.py` | `hello` |
| Point-to-point communication | `point_to_point.py` | `p2p` |
| Avoiding deadlock | `deadlock_problems.py` | `safe`, `sendrecv`, `deadlock` |
| Broadcast | `broadcast.py` | `broadcast` |
| Scatter | `scatter.py` | `scatter` |
| Gather | `gather.py` | `gather` |
| Alltoall | `alltoall.py` | `alltoall` |
| Reduction | `reduction.py` | `reduce` |
| Virtual topology (mesh and torus) | `virtual_topology.py` | `mesh`, `torus` |

`distributed_statistics.py` (`stats`) is the added mini-project. It combines
scatter, reduce, broadcast and gather.

## Changes from the book

- **Deadlock:** the book's listings do not match its explanation. Its "deadlock"
  code has one process send first, and its final "solution" has both send first,
  which only works while MPI can buffer the message. Here `deadlock` has both
  receive first, and `safe` uses opposite orders.
- **Reduction:** `dtype=int` replaces `numpy.int`, which NumPy has removed.
- **Topology:** one `--periodic` option replaces editing the source. Each
  process prints one line, using its rank in the grid.
- Examples that need a certain number of processes say so instead of failing.

## Project structure

```text
chapter-04-distributed-statistics/
├── README.md
├── requirements.txt
├── mpi_lab.py                  # menu that runs the examples
├── distributed_statistics.py   # mini-project
├── hello_world_mpi.py
├── point_to_point.py
├── deadlock_problems.py
├── broadcast.py
├── scatter.py
├── gather.py
├── alltoall.py
├── reduction.py
└── virtual_topology.py
```

## Setup instructions

You need two things besides Python 3:

1. **An MPI runtime.** On Windows, install
   [Microsoft MPI](https://learn.microsoft.com/en-us/message-passing-interface/microsoft-mpi)
   (`msmpisetup.exe`), then open a new terminal so `mpiexec` is found. The book
   uses MPICH. On Linux or macOS, install MPICH or Open MPI.
2. **The Python packages:**

```powershell
pip install -r requirements.txt
```

## How to run the project

Run these from inside this folder.

```powershell
python mpi_lab.py stats
```

```powershell
python mpi_lab.py all
```

Or call `mpiexec` yourself:

```powershell
mpiexec -n 5 python gather.py
```

`all` skips `deadlock`, which never finishes. Run it on its own and stop it with
Ctrl+C:

```powershell
python mpi_lab.py deadlock
```

With Open MPI, asking for more processes than you have cores needs the
`--oversubscribe` option.

## Expected output

Lines from different processes can appear in any order.

`hello`: `hello world from process 0` to `4`.

`p2p`: each process prints its rank, process 4 receives `10000000` and process 8
receives `hello`.

`safe` and `sendrecv`: process 1 receives `b` and process 5 receives `a`.

`deadlock`: the six ranks are printed, then the program waits forever.

`broadcast`: all ten processes show `variable shared = 100`.

`scatter`: process 0 receives 1, process 1 receives 2, and so on up to 10.

`gather`: process 0 receives 4, 9, 16 and 25 from processes 1 to 4.

`alltoall`:

```text
 process 0 sending [0 1 2 3 4] receiving [0 0 0 0 0]
 process 1 sending [0 2 4 6 8] receiving [1 2 3 4 5]
 ...
 process 4 sending [ 0  5 10 15 20] receiving [ 4  8 12 16 20]
```

`reduce`: process 0 shows the sums
`[  0  55 110 165 220 275 330 385 440 495]`; the others show zeros.

`mesh`: in the 2 x 2 grid, process 0 has `DOWN = 2` and `RIGHT = 1`, and no
neighbour (a negative value) above or to the left.

`torus`: process 0 has `UP = 2 DOWN = 2 LEFT = 1 RIGHT = 1`.

`stats`: 25,000 numbers per process, a mean near 50, a minimum near 0, a maximum
near 100 and a standard deviation near 28.9.
