"""Recipe: GPU programming with Numba. Matrix multiplication with @guvectorize.

As written here (and in the book) Numba compiles this for the CPU.
"""
import numpy as np
from numba import guvectorize


# Types of the arguments, then how their dimensions relate
@guvectorize(["void(int64[:,:], int64[:,:], int64[:,:])"],
             "(m,n),(n,p)->(m,p)")
def matmul(A, B, C):
    m, n = A.shape
    n, p = B.shape
    for i in range(m):
        for j in range(p):
            C[i, j] = 0
            for k in range(n):
                C[i, j] += A[i, k] * B[k, j]


dim = 10
A = np.random.randint(dim, size=(dim, dim), dtype=np.int64)
B = np.random.randint(dim, size=(dim, dim), dtype=np.int64)

C = matmul(A, B)  # the output matrix is created for us

print("INPUT MATRIX A")
print(":\n%s" % A)
print("INPUT MATRIX B")
print(":\n%s" % B)
print("RESULT MATRIX C = A*B")
print(":\n%s" % C)
print("Matches NumPy:", np.array_equal(C, A @ B))
