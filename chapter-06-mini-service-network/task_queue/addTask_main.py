"""Recipe: Celery. Send the add task to a worker."""
import addTask

if __name__ == "__main__":
    # delay() puts a message in the queue and returns immediately.
    # The answer appears in the worker's terminal.
    result = addTask.add.delay(5, 5)
    print("Task sent, id:", result.id)
