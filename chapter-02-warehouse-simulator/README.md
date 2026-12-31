# Chapter 2: Thread-Based Parallelism

Mini-project: **Warehouse Simulator**

## Project objective

Learn how to create threads and how to stop them from getting in each other's
way, using one small warehouse-themed scenario for each tool in the chapter.

## Concepts covered

A **thread** is a flow of execution inside a process. Threads of one process
share its memory, so they are cheap to create and switch, but shared data needs
protection. A thread moves between the states *ready*, *running* and *blocked*.

| Tool | What it does |
|------|--------------|
| `Thread` | runs a function at the same time as the rest of the program |
| `start()` / `join()` | begin a thread / wait for it to finish |
| `Thread` subclass | put the thread's work in its `run()` method |
| `Lock` | only one thread at a time may hold it |
| `RLock` | a lock the same thread can take again; released as often as taken, and only by its owner |
| `Semaphore` | a counter: `release()` adds one, `acquire()` takes one or waits |
| `Condition` | wait until another thread says something has changed |
| `Event` | a flag: `set()`, `clear()`, `wait()` |
| `Barrier` | everyone waits until a set number of threads has arrived |
| `Queue` | a safe way to pass items between threads (`put`, `get`, `task_done`, `join`) |

Because of the GIL (see Chapter 1), these threads do not speed up heavy
calculations. They suit work that spends its time waiting, like the `sleep`
calls here.

## Cookbook code snippets implemented

| Recipe | File | Scenario name |
|--------|------|---------------|
| Defining a thread | `thread_definition.py` | `define` |
| Determining the current thread | `current_thread.py` | `current` |
| Defining a thread subclass | `thread_subclass.py` | `subclass` |
| Lock (both release positions) | `thread_lock.py` | `lock` |
| RLock | `thread_rlock.py` | `rlock` |
| Semaphore | `thread_semaphore.py` | `semaphore` |
| Condition | `thread_condition.py` | `condition` |
| Event | `thread_event.py` | `event` |
| Barrier | `thread_barrier.py` | `barrier` |
| Queue | `thread_queue.py` | `queue` |

## Changes from the book

- **Event and Queue:** the book's consumers loop forever, so those programs
  never end. A `None` item now tells each consumer to stop.
- **Event:** the book calls `set()` and then `clear()` at once, so a busy
  consumer can miss the signal. Here the consumer clears the flag itself and
  then empties the list, oldest item first.
- **Condition:** `while` replaces `if` around `wait()`, so the thread checks the
  shelf again after waking.
- **Current thread:** `current_thread().name` replaces the deprecated
  `currentThread().getName()`.
- **RLock:** the final number of items is printed.
- Each file has a `main(scale)` function so that the menu can shorten the waits.
  Messages are printed with their newline in one piece, so lines from different
  threads do not run together.

## Project structure

```text
chapter-02-warehouse-simulator/
├── README.md
├── warehouse_simulator.py   # menu that runs the scenarios
├── thread_definition.py
├── current_thread.py
├── thread_subclass.py
├── thread_lock.py
├── thread_rlock.py
├── thread_semaphore.py
├── thread_condition.py
├── thread_event.py
├── thread_barrier.py
└── thread_queue.py
```

## Setup instructions

You need Python 3 (tested with 3.14.5). Only the standard library is used.

## How to run the project

Run these from inside this folder. With no scenario name, the list is shown.

```powershell
python warehouse_simulator.py
```

```powershell
python warehouse_simulator.py lock
```

Run everything with waits ten times shorter:

```powershell
python warehouse_simulator.py all --fast
```

Each file also runs on its own at full speed:

```powershell
python thread_barrier.py
```

At full speed, all scenarios together take about three minutes. The lock,
semaphore and condition scenarios are the longest.

## Expected output

Thread order, random numbers, times and process IDs differ from run to run.

`current`: the three threads overlap.

```text
function_A--> starting
function_B--> starting
function_C--> starting
function_B--> exiting
function_A--> exiting
function_C--> exiting
```

`lock`: when released after the job, the workers go one at a time. When
released before it, all nine start before the jobs finish, and the total time
drops to about that of the longest job.

```text
---> Thread#1 running, belonging to process ID 2580
---> Thread#1 over
---> Thread#2 running, belonging to process ID 2580
---> Thread#2 over
```

`rlock`: the box ends with items added minus items removed.

```text
N° 14 items to ADD
N° 4 items to REMOVE
REMOVED one item -->3 item to REMOVE
ADDED one item -->13 item to ADD
```

`semaphore`: ten rounds; the consumer always waits for the producer.

```text
2026-12-31 22:29:56,561 Thread-1 (consumer) INFO     Consumer is waiting
2026-12-31 22:29:56,863 Thread-2 (producer) INFO     Producer notify: item number 324
2026-12-31 22:29:56,863 Thread-1 (consumer) INFO     Consumer notify: item number 324
```

`condition`: the shelf never holds more than 10 items.

```text
2026-12-31 22:30:00,582 Producer          INFO     total items 1
2026-12-31 22:30:00,638 Producer          INFO     total items 2
2026-12-31 22:30:00,689 Producer          INFO     total items 3
2026-12-31 22:30:00,732 Consumer          INFO     consumed 1 item
```

`event`: five items, each received once.

```text
2026-12-31 22:30:05,770 Producer          INFO     Producer notify: item 55 appended by Producer
2026-12-31 22:30:05,771 Consumer          INFO     Consumer notify: 55 popped by Consumer
```

`barrier`: the race ends only when all three runners have arrived.

```text
START RACE!!!!
Louie reached the barrier at: Thu Dec 31 22:30:07 2026
Huey reached the barrier at: Thu Dec 31 22:30:07 2026
Dewey reached the barrier at: Thu Dec 31 22:30:07 2026
Race over!
```

`queue`: each item is taken by exactly one of the three consumers.

```text
Producer notify : item N°45 appended to queue by Thread-1
Consumer notify : 45 popped from queue by Thread-2
```
