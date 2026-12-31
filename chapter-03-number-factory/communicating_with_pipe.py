"""Recipe: Using pipes to exchange objects.

create_items  --pipe_1-->  multiply_items  --pipe_2-->  main program
"""
import multiprocessing


def create_items(pipe):
    output_pipe, _ = pipe
    for item in range(10):
        output_pipe.send(item)
    output_pipe.close()


def multiply_items(pipe_1, pipe_2):
    close, input_pipe = pipe_1
    close.close()  # this process only reads from pipe_1
    output_pipe, _ = pipe_2
    try:
        while True:
            item = input_pipe.recv()
            output_pipe.send(item * item)
    except EOFError:  # raised when the sending end has been closed everywhere
        output_pipe.close()


if __name__ == "__main__":
    pipe_1 = multiprocessing.Pipe(True)
    process_pipe_1 = multiprocessing.Process(target=create_items,
                                             args=(pipe_1,))
    process_pipe_1.start()

    pipe_2 = multiprocessing.Pipe(True)
    process_pipe_2 = multiprocessing.Process(target=multiply_items,
                                             args=(pipe_1, pipe_2))
    process_pipe_2.start()

    # The main program must close its copies of the sending ends,
    # or EOFError is never raised.
    pipe_1[0].close()
    pipe_2[0].close()

    try:
        while True:
            print(pipe_2[1].recv())
    except EOFError:
        print("End")

    process_pipe_1.join()
    process_pipe_2.join()
