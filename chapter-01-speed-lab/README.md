# Chapter 1: Getting Started with Parallel Computing and Python

Mini-project: **Speed Lab**

## Project objective

Run the same work serially, with threads and with processes, measure each one,
and see which is faster and why.

## Concepts covered

### Why parallel computing
Single processors hit a heat and power limit, so computers gained more cores.
Software has to split its work to use them.

### Flynn's taxonomy
| Class | Meaning | Example |
|-------|---------|---------|
| SISD | one instruction stream, one data stream | a single-core computer |
| SIMD | same instruction on many data items | GPUs |
| MISD | many instructions on the same data | rarely built |
| MIMD | many instructions on many data items | multi-core PCs, clusters |

### Memory organization
- **Shared memory:** all processors use the same memory. Sharing is fast, but
  access must be synchronized. Variants: UMA, NUMA, NoRMA, COMA.
- **Distributed memory:** each processor has its own memory and they exchange
  messages.
- **Also:** massively parallel processors (MPP), clusters and heterogeneous
  (CPU + GPU) systems.

### Programming models
Shared memory, multithreading, message passing and data parallelism.

### Designing a parallel program
1. **Task decomposition:** split the data (domain) or the operations (functional).
2. **Task assignment:** share the tasks out, balancing the load.
3. **Agglomeration:** merge tiny tasks to reduce communication cost.
4. **Mapping:** decide which processor runs each task (for example
   manager/worker).

### Measuring performance
| Measure | Formula |
|---------|---------|
| Speedup | `S = Ts / Tp` |
| Efficiency | `E = S / p` |
| Scaling | staying efficient as problem size and processors grow together |
| Amdahl's law (fixed work) | `S = 1 / ((1 - P) + P / N)` |
| Gustafson's law (growing work) | `S = N - a * (N - 1)` |

`Ts` is the serial time, `Tp` the parallel time, `p` and `N` the number of
processors, `P` the parallel fraction and `a` the serial fraction.

### Python, processes, threads and the GIL
- Threads share memory and are cheap to start.
- Processes have separate memory and are more expensive to start.
- In the standard CPython interpreter, the Global Interpreter Lock (GIL) lets
  only one thread run Python code at a time. So threads do not speed up
  CPU-bound work, but processes can.

## Cookbook code snippets implemented

| Cookbook snippet | File |
|------------------|------|
| `do_something.py` | `do_something.py` |
| `serial_test.py` | `serial_test.py` |
| `multithreading_test.py` | `multithreading_test.py` |
| `multiprocessing_test.py` | `multiprocessing_test.py` |
| Performance formulas | `metrics.py` |
| "Introducing Python" refresher | `python_basics.py` |

`speed_lab.py` is the added part that ties them together. The book's section on
installing `pip` is not a script; see Setup.

## Changes from the book

- `multithreading_test.py` uses `target=do_something, args=(...)`. The book's
  `target=list_append(size, out_list)` calls a function immediately in the main
  thread, so its threads do no work.
- `serial_test.py` loops over `n_exec` runs. The book writes `range(0, exec)`,
  which is an error.
- `time.perf_counter()` replaces `time.time()` for measuring durations.
- The multiprocessing test checks that every process succeeded.
- Amdahl's law: the book says a 90% parallel program can reach a speedup of at
  most 9. The formula gives 10.
- Refresher typos (broken quotes, indentation and line breaks) are fixed, and
  the file example uses a temporary folder.

## Project structure

```text
chapter-01-speed-lab/
├── README.md
├── do_something.py          # the shared workload
├── serial_test.py
├── multithreading_test.py
├── multiprocessing_test.py
├── metrics.py               # speedup, efficiency, Amdahl, Gustafson
├── speed_lab.py             # comparison report
└── python_basics.py         # Python refresher
```

## Setup instructions

You need Python 3 (tested with 3.14.5). Nothing else has to be installed.

The book also covers `pip`, Python's package installer (`pip install PACKAGE`,
`pip install -U pip`). This chapter does not need it.

The default size builds 10 lists of 10 million numbers. The process version
holds several of them at once and can need about 3 GB of free memory. On a
smaller computer, pass a smaller size.

## How to run the project

Run these from inside this folder.

```powershell
python speed_lab.py
```

A quicker run with smaller lists:

```powershell
python speed_lab.py 1000000
```

The individual scripts also accept a size:

```powershell
python serial_test.py
```

```powershell
python multithreading_test.py
```

```powershell
python multiprocessing_test.py
```

```powershell
python python_basics.py
```

## Expected output

From `python speed_lab.py` on a computer with 8 logical CPUs. Your times will
differ.

```text
10 runs of 10,000,000 numbers, 8 logical CPUs

version     seconds  speedup  efficiency
serial        23.28     1.00        1.00
threads       28.94     0.80        0.10
processes      6.34     3.67        0.46

Theory, for a program that is 90% parallel (10% serial):
processors   Amdahl  Gustafson
         1     1.00       1.00
         2     1.82       1.90
         4     3.08       3.70
         8     4.71       7.30
        16     6.40      14.50
      1000     9.91     900.10
```

What this shows:

- **Threads** were no faster than serial (here slower), because of the GIL.
- **Processes** were clearly faster, but not 8 times faster. Starting processes
  costs time, and the processors share memory and other hardware.
- With very small sizes, processes can lose to serial because start-up time is
  larger than the work.
