"""Element-wise sum of two vectors with PyCUDA."""
import numpy as np
import pycuda.autoinit  # noqa: F401
from pycuda import gpuarray
from pycuda.elementwise import ElementwiseKernel

vector_dimension = 100
# int32 matches the "int" type of the kernel
vector_a = np.random.randint(100, size=vector_dimension).astype(np.int32)
vector_b = np.random.randint(100, size=vector_dimension).astype(np.int32)

a_gpu = gpuarray.to_gpu(vector_a)
b_gpu = gpuarray.to_gpu(vector_b)
result_gpu = gpuarray.empty_like(a_gpu)

elementwise_sum = ElementwiseKernel("int *a, int *b, int *c",
                                    "c[i] = a[i] + b[i]", "elementwise_sum")
elementwise_sum(a_gpu, b_gpu, result_gpu)

print("PyCUDA ELEMENTWISE SUM OF TWO VECTORS")
print("VECTOR LENGTH = %s" % vector_dimension)
print("INPUT VECTOR A")
print(vector_a)
print("INPUT VECTOR B")
print(vector_b)
print("OUTPUT VECTOR RESULT A + B")
print(result_gpu.get())
