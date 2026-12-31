# Chapter 5: Asynchronous Programming

Mini-project: **Async Task Console**

> This code has not been run or tested yet. The expected output below comes from
> the cookbook and from reading the code.

## Project objective

Learn to run tasks on thread and process pools, and to interleave many tasks on
a single thread with `asyncio`.

## Concepts covered

In asynchronous programming one thread switches between tasks. A task gives up
control at chosen points (`await`), while with threads the operating system
decides when to switch.

| Tool | What it does |
|------|--------------|
| `ThreadPoolExecutor`, `ProcessPoolExecutor` | reuse a fixed set of workers |
| `submit()` | give work to a pool and get a `Future` back |
| Event loop | runs scheduled callbacks and tasks one at a time |
| `call_soon`, `call_later` | schedule a function on the loop |
| Coroutine (`async def`) | a function that can pause and resume |
| `await` | pause until another coroutine or future finishes |
| Task (`create_task`) | a coroutine scheduled to run on the loop |
| Future | a result that will arrive later; can have callbacks |

## Cookbook code snippets implemented

| Recipe | File | Demo name |
|--------|------|-----------|
| `concurrent.futures` pools | `concurrent_futures_pooling.py` | `pool` |
| Event loop | `asyncio_event_loop.py` | `loop` |
| Coroutines (state machine) | `asyncio_coroutine.py` | `states` |
| `async`/`await` hello world | `hello_async.py` | `hello` |
| Tasks | `asyncio_task_manipulation.py` | `tasks` |
| Futures | `asyncio_and_futures.py` | `futures` |

## Changes from the book

The book's asyncio code no longer works on current Python versions.

- `async def` and `await` replace `@asyncio.coroutine` and `yield from`.
- `asyncio.run()`, `new_event_loop()` and `create_task()` replace
  `get_event_loop()` and `asyncio.Task()`.
- The state machine uses `await asyncio.sleep(1)` instead of `time.sleep(1)`,
  which would block the event loop. The event loop demo keeps `time.sleep`, as
  it shows callbacks that run one after another.
- `time.perf_counter()` replaces `time.clock()`, which was removed.
- The pool, event loop and futures demos accept optional arguments.

## Project structure

```text
chapter-05-async-task-console/
├── README.md
├── async_console.py                # menu that runs the demos
├── concurrent_futures_pooling.py
├── asyncio_event_loop.py
├── asyncio_coroutine.py
├── hello_async.py
├── asyncio_task_manipulation.py
└── asyncio_and_futures.py
```

## Setup instructions

You need Python 3.7 or newer. Only the standard library is used.

## How to run the project

Run these from inside this folder.

```powershell
python async_console.py
```

```powershell
python async_console.py tasks
```

```powershell
python async_console.py all
```

The `pool` demo counts to 100 million thirty times and the `loop` demo runs for
about a minute. For quicker runs:

```powershell
python concurrent_futures_pooling.py 1000000
```

```powershell
python asyncio_event_loop.py 20
```

```powershell
python asyncio_and_futures.py 1 10 --swap
```

## Expected output

Random choices and timings differ between runs.

`pool`: items 1 to 10 are printed three times, each followed by a time. The
process pool should be the fastest. The thread pool should be about as slow as
the sequential run, because of the GIL.

```text
Item 1, result 100000000
...
Sequential Execution in ... seconds
```

`loop`:

```text
task_A called
task_B called
task_C called
task_A called
...
```

`states`: one possible path.

```text
Finite State Machine simulation with Asyncio Coroutine
Start State called

...evaluating...
...evaluating...
...stop computation...
Resume of the Transition:
Start State calling State 1 with transition value = 1
State 1 calling State 3 with transition value = 0
State 3 calling End State with transition value = 1
```

`hello`: `Hello, world!`

`tasks`: the three calculations take turns, ending with:

```text
Asyncio.Task - factorial(10) = 3628800
...
Asyncio.Task - fibonacci(10) = 55
Asyncio.Task - binomial_coefficient(20, 10) = 184756.0
```

`futures` (with 5 and 5):

```text
First coroutine (sum of N integers) result = 15
Second coroutine (factorial) result = 120
```
