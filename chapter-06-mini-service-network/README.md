# Chapter 6: Distributed Python

Mini-project: **Mini Service Network**

> This code has not been run or tested yet. The expected output below comes from
> the cookbook and from reading the code.

## Project objective

Build small services that talk to each other in three ways: raw sockets, a task
queue and remote method calls. Everything runs on one computer.

## Concepts covered

- **Distributed computing:** programs that may run on different machines and
  cooperate over a network.
- **Client-server:** the client starts a request; the server waits and answers.
- **Sockets:** the low-level ends of a connection, identified by IP address and
  port. TCP (stream) sockets are reliable and connection-oriented; UDP
  (datagram) sockets are not.
- **Three-tier applications:** presentation, business logic and data access.
- **Celery:** puts tasks in a queue held by a **message broker** (RabbitMQ);
  **workers** take them and run them.
- **RMI with Pyro4:** call a method on an object in another process through a
  **proxy**. A **name server** finds objects by name.

## Cookbook code snippets implemented

| Recipe | Files |
|--------|-------|
| Socket time server and client | `sockets/time_server.py`, `time_client.py` |
| Socket file transfer | `sockets/file_server.py`, `file_client.py`, `mytext.txt` |
| Celery task | `task_queue/addTask.py`, `addTask_main.py` |
| Pyro4 remote method call | `remote_objects/pyro_server.py`, `pyro_client.py` |
| Pyro4 chain topology | `remote_objects/chainTopology.py`, `server_chain.py`, `client_chain.py` |

## Changes from the book

- Sockets use `127.0.0.1`, so the servers are not open to your network.
- The servers can be stopped with Ctrl+C.
- **File transfer:** the book's listing calls the server `client.py` and closes
  the file inside the sending loop. It also sends a thank-you text that ends up
  inside the received file; that text has been removed.
- **Celery:** the Windows environment variable is set in `addTask.py`.
- **Pyro4 client:** the unused question about the object's URI was removed.
- **Chain:** one `server_chain.py` takes the server number instead of three
  nearly identical files, and each call makes a new proxy.

## Project structure

```text
chapter-06-mini-service-network/
├── README.md
├── requirements.txt
├── sockets/
│   ├── time_server.py
│   ├── time_client.py
│   ├── file_server.py
│   ├── file_client.py
│   └── mytext.txt
├── task_queue/
│   ├── addTask.py
│   └── addTask_main.py
└── remote_objects/
    ├── pyro_server.py
    ├── pyro_client.py
    ├── chainTopology.py
    ├── server_chain.py
    └── client_chain.py
```

## Setup instructions

The socket examples need only Python 3. For the rest:

```powershell
pip install -r requirements.txt
```

Celery also needs a RabbitMQ server. Install
[Erlang](https://www.erlang.org/downloads) and then
[RabbitMQ](https://www.rabbitmq.com/docs/download), and check that the RabbitMQ
service is running.

Celery does not officially support Windows, and Pyro4 is an old library (its
successor is Pyro5). Neither has been checked here with your Python version.

## How to run the project

Each command goes in its own terminal, opened in the folder named.

### Sockets (folder `sockets`)

Terminal 1, then terminal 2:

```powershell
python time_server.py
```

```powershell
python time_client.py
```

For the file transfer, do the same with these:

```powershell
python file_server.py
```

```powershell
python file_client.py
```

### Celery (folder `task_queue`)

Terminal 1:

```powershell
celery -A addTask worker --loglevel=info
```

Terminal 2:

```powershell
python addTask_main.py
```

If the worker receives the task but fails on Windows, start it with
`--pool=solo` added.

### Pyro4 (folder `remote_objects`)

Terminal 1, the name server:

```powershell
python -m Pyro4.naming
```

Terminals 2 and 3:

```powershell
python pyro_server.py
```

```powershell
python pyro_client.py
```

For the chain, keep the name server running and start the three servers in
separate terminals, then the client:

```powershell
python server_chain.py 1
```

```powershell
python server_chain.py 2
```

```powershell
python server_chain.py 3
```

```powershell
python client_chain.py
```

## Expected output

**Time:** the server prints `Connected with[addr],[port]('127.0.0.1', ...)` and
the client prints `Time connection server:` followed by the date and time.

**File transfer:** the client creates `received.txt`, a copy of `mytext.txt`.

**Celery:** the worker lists `addTask.add`, then logs that the task succeeded
with the result `10`.

**Pyro4:** after you type a name such as `Ruvika`, the client prints
`Hi welcome Ruvika`.

**Chain:** the client prints

```text
Result=['passed on from 1', 'passed on from 2', 'passed on from 3', 'complete at 1']
```
