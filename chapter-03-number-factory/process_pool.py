"""Recipe: Using a process pool (data parallelism)."""
import multiprocessing


def function_square(data):
    return data * data


def f(x):
    return x + 10


if __name__ == "__main__":
    # Four processes share the work of squaring 100 numbers
    inputs = list(range(0, 100))
    pool = multiprocessing.Pool(processes=4)
    pool_outputs = pool.map(function_square, inputs)  # results keep their order
    pool.close()  # no more tasks will be sent
    pool.join()   # wait for the workers to finish
    print("Pool :", pool_outputs)

    # The book's second example: five workers. "with" cleans the pool up.
    with multiprocessing.Pool(processes=5) as p:
        print(p.map(f, [1, 2, 3, 5, 6, 7, 8, 9, 10]))
