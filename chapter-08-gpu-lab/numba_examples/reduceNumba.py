"""Recipe: Reduction with Numba. Turn a two-number sum into an array sum.

This version runs on the CPU, so it needs no NVIDIA GPU.
"""
import numpy
from numba import vectorize


@vectorize(["int64(int64, int64)"])
def sum_reduce(a, b):
    return a + b


A = numpy.arange(10000, dtype=numpy.int64) + 1
print("vector to reduce =", A)

# reduce() applies the function pair by pair until one value is left
got = sum_reduce.reduce(A)
print("result =", got)
