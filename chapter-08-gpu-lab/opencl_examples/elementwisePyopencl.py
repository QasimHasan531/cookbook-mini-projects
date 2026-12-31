"""Recipe: Element-wise expressions with PyOpenCL."""
import numpy as np
import pyopencl as cl
import pyopencl.array as cl_array
from pyopencl.elementwise import ElementwiseKernel

context = cl.create_some_context()  # may ask which device to use
queue = cl.CommandQueue(context)

vector_dimension = 100
vector_a = cl_array.to_device(
    queue, np.random.randint(100, size=vector_dimension).astype(np.int32))
vector_b = cl_array.to_device(
    queue, np.random.randint(100, size=vector_dimension).astype(np.int32))
result_vector = cl_array.empty_like(vector_a)

# Arguments, operation and kernel name. No kernel source file is needed.
elementwiseSum = ElementwiseKernel(context, "int *a, int *b, int *c",
                                   "c[i] = a[i] + b[i]", "sum")
elementwiseSum(vector_a, vector_b, result_vector)

print("PyOpenCL ELEMENTWISE SUM OF TWO VECTORS")
print("VECTOR LENGTH = %s" % vector_dimension)
print("INPUT VECTOR A")
print(vector_a.get())  # get() copies the data back to the host
print("INPUT VECTOR B")
print(vector_b.get())
print("OUTPUT VECTOR RESULT A + B")
print(result_vector.get())
