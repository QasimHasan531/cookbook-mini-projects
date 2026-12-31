# Cookbook Mini-Projects

Nine small, independent projects, one for each chapter of *Python Parallel
Programming Cookbook* (2nd edition) by Giancarlo Zaccone. Each folder has its
own README with the concepts, setup, commands and expected output.

## The projects

| # | Folder | Project | Topic | Status |
|---|--------|---------|-------|--------|
| 1 | `chapter-01-speed-lab` | Speed Lab | serial, threads and processes | run |
| 2 | `chapter-02-warehouse-simulator` | Warehouse Simulator | threads and synchronization | run |
| 3 | `chapter-03-number-factory` | Number Factory | processes | not run |
| 4 | `chapter-04-distributed-statistics` | Distributed Statistics | message passing with MPI | not run |
| 5 | `chapter-05-async-task-console` | Async Task Console | futures and asyncio | not run |
| 6 | `chapter-06-mini-service-network` | Mini Service Network | sockets, Celery, Pyro4 | not run |
| 7 | `chapter-07-hello-cloud` | Hello Cloud | Flask, Docker, AWS Lambda | not run |
| 8 | `chapter-08-gpu-lab` | GPU Lab | PyCUDA, PyOpenCL, Numba | not run |
| 9 | `chapter-09-bug-hunt` | Bug Hunt | debugging and testing | not run |

## What each one needs

Every project needs Python 3. Chapters 1 and 2 were run with Python 3.14.5.

| # | Python packages | Other software or accounts |
|---|-----------------|----------------------------|
| 1 | none | about 3 GB of free memory at the default size |
| 2 | none | none |
| 3 | none | none |
| 4 | `mpi4py`, `numpy` | an MPI runtime (Microsoft MPI on Windows) |
| 5 | none | none |
| 6 | `celery`, `Pyro4` (not for sockets) | Erlang and RabbitMQ for Celery |
| 7 | `flask` (not for Lambda locally) | Docker; PythonAnywhere and AWS accounts |
| 8 | `numpy`, `pyopencl`, `numba`, `pycuda` | OpenCL driver; NVIDIA GPU and CUDA Toolkit for PyCUDA |
| 9 | `rpdb`, `pytest` (not for pdb and unittest) | a telnet client for rpdb; `winpdb-reborn` is optional |

Where packages are needed, install them from that project's folder:

```powershell
pip install -r requirements.txt
```

Chapter 7 has a `requirements.txt` in each of its `pythonanywhere` and `docker`
folders. Chapter 8 lists PyCUDA separately, in `requirements-cuda.txt`.

Some of these libraries are old or slow to support new Python versions, so they
may fail to install or run. AWS can charge money.

## A first command for each

Open a terminal in the folder shown, then run the command.

| # | Folder | Command |
|---|--------|---------|
| 1 | `chapter-01-speed-lab` | `python speed_lab.py 1000000` |
| 2 | `chapter-02-warehouse-simulator` | `python warehouse_simulator.py all --fast` |
| 3 | `chapter-03-number-factory` | `python number_factory.py all` |
| 4 | `chapter-04-distributed-statistics` | `python mpi_lab.py stats` |
| 5 | `chapter-05-async-task-console` | `python async_console.py tasks` |
| 6 | `chapter-06-mini-service-network\sockets` | `python time_server.py`, then `python time_client.py` in a second terminal |
| 7 | `chapter-07-hello-cloud\serverless` | `python lambda_function.py` |
| 8 | `chapter-08-gpu-lab` | `python gpu_lab.py numba` |
| 9 | `chapter-09-bug-hunt\bug_hunt` | `python -m unittest -v test_gradebook` (fails until you fix the bugs) |

A good order for testing is 1, 2, 3, 5 and 9 first, since their main examples
need nothing extra.
