# Chapter 3: Process-Based Parallelism

Mini-project: **Number Factory**

> This code has not been run or tested yet. The expected output below comes from
> the cookbook and from reading the code.

## Project objective

Learn to create, control and connect processes with the `multiprocessing`
module, using small number-processing scenarios.

## Concepts covered

Each process has its own memory and its own Python interpreter, so processes
can run Python code at the same time, unlike threads under the GIL. To work
together they have to pass messages or use shared synchronization objects.

| Tool | What it does |
|------|--------------|
| `Process`, `start()`, `join()` | create, run and wait for a process |
| `name`, `current_process()` | identify processes |
| `daemon` | a background process, stopped when the main program ends |
| `terminate()`, `is_alive()`, `exitcode` | stop a process and check how it ended |
| `Process` subclass | put the work in its `run()` method |
| `Queue` | first-in, first-out channel between processes |
| `Pipe` | a connection with two ends (`send`, `recv`) |
| `Barrier`, `Lock` | synchronize processes |
| `Pool`, `map` | share a list of inputs between worker processes |

The chapter also lists `Event`, `Condition`, `Semaphore` and `RLock`. They work
like the threading versions in Chapter 2.

## Cookbook code snippets implemented

| Recipe | File | Scenario name |
|--------|------|---------------|
| Spawning a process | `spawning_processes.py` | `spawn` |
| Spawning, separate target file | `spawning_processes_namespace.py`, `my_func.py` | `namespace` |
| Naming a process | `naming_processes.py` | `name` |
| Background processes | `run_background_processes.py` | `daemon`, `nodaemon` |
| Killing a process | `killing_processes.py` | `kill` |
| Process subclass | `process_in_subclass.py` | `subclass` |
| Queue | `communicating_with_queue.py` | `queue` |
| Pipes | `communicating_with_pipe.py` | `pipe` |
| Barrier | `processes_barrier.py` | `barrier` |
| Process pool (both examples) | `process_pool.py` | `pool` |

## Changes from the book

- **Queue:** the book's consumer stops as soon as the queue looks empty, which
  can happen before the producer has added anything. The producer now sends
  `None` as a stop signal.
- **Background processes:** one file with a `--no-daemon` option replaces the
  book's two versions.
- **Barrier:** the main program joins its processes.
- **Pool:** the second example uses `with` to clean up the pool.
- Some messages are printed with their newline in one piece, to keep lines from
  different processes apart.

## Project structure

```text
chapter-03-number-factory/
├── README.md
├── number_factory.py                  # menu that runs the scenarios
├── spawning_processes.py
├── spawning_processes_namespace.py
├── my_func.py
├── naming_processes.py
├── run_background_processes.py
├── killing_processes.py
├── process_in_subclass.py
├── communicating_with_queue.py
├── communicating_with_pipe.py
├── processes_barrier.py
└── process_pool.py
```

## Setup instructions

You need Python 3. Only the standard library is used.

## How to run the project

Run these from inside this folder, in a terminal (not IDLE).

```powershell
python number_factory.py
```

```powershell
python number_factory.py pipe
```

```powershell
python number_factory.py all
```

Each scenario file can also be run directly:

```powershell
python process_pool.py
```

The `queue` scenario is the slowest, at roughly half a minute.

## Expected output

The order of lines from different processes can change between runs.

`spawn` and `namespace`:

```text
calling myFunc from process n°: 0
calling myFunc from process n°: 1
output from myFunc is :0
...
```

`name`:

```text
Starting process name = myFunc process
Starting process name = Process-2
Exiting process name = Process-2
Exiting process name = myFunc process
```

`daemon` usually shows only `NO_background_process` (digits 5 to 9).
`nodaemon` shows both processes (digits 0 to 9).

`kill`: the process is stopped almost at once, so `foo` may print nothing. The
last lines show that it is no longer alive and:

```text
Process exit code: -15
```

`subclass`: `called run method by MyProcess-1` up to `MyProcess-10`.

`queue`: ten "appended" and ten "popped" lines mixed with queue sizes, ending
with `no more items`.

`pipe`: the squares `0 1 4 9 16 25 36 49 64 81`, one per line, then `End`.

`barrier`: `p1` and `p2` show the same or nearly the same time. `p3` and `p4` do
not wait.

`pool`:

```text
Pool : [0, 1, 4, 9, ..., 9604, 9801]
[11, 12, 13, 15, 16, 17, 18, 19, 20]
```
