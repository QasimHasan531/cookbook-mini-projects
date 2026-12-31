"""Recipe: Celery. A task that adds two numbers.

Needs a running RabbitMQ server. Start a worker from this folder with:
    celery -A addTask worker --loglevel=info
"""
import os

# The book's Windows setup: Celery needs this variable there
if os.name == "nt":
    os.environ.setdefault("FORKED_BY_MULTIPROCESSING", "1")

from celery import Celery

# The broker carries messages from the program to the workers
app = Celery("addTask", broker="amqp://guest@localhost//")


@app.task  # registers the function as a task that workers can run
def add(x, y):
    return x + y
