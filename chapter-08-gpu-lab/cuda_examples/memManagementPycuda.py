"""Recipe: Memory management with PyCUDA. Multiply two matrices on the GPU."""
import numpy as np
import pycuda.autoinit  # noqa: F401
from pycuda import compiler, gpuarray

# %(MATRIX_SIZE)s is replaced by the number before the kernel is compiled.
# Each thread calculates one element of the result.
kernel_code_template = """
__global__ void MatrixMulKernel(float *a, float *b, float *c)
{
    int tx = threadIdx.x;
    int ty = threadIdx.y;
    float Pvalue = 0;
    for (int k = 0; k < %(MATRIX_SIZE)s; ++k) {
        float Aelement = a[ty * %(MATRIX_SIZE)s + k];
        float Belement = b[k * %(MATRIX_SIZE)s + tx];
        Pvalue += Aelement * Belement;
    }
    c[ty * %(MATRIX_SIZE)s + tx] = Pvalue;
}
"""

MATRIX_SIZE = 5

a_cpu = np.random.randn(MATRIX_SIZE, MATRIX_SIZE).astype(np.float32)
b_cpu = np.random.randn(MATRIX_SIZE, MATRIX_SIZE).astype(np.float32)
c_cpu = np.dot(a_cpu, b_cpu)  # reference result from the CPU

# Copy the inputs to the device and reserve room for the output
a_gpu = gpuarray.to_gpu(a_cpu)
b_gpu = gpuarray.to_gpu(b_cpu)
c_gpu = gpuarray.empty((MATRIX_SIZE, MATRIX_SIZE), np.float32)

mod = compiler.SourceModule(
    kernel_code_template % {"MATRIX_SIZE": MATRIX_SIZE})
matrixmul = mod.get_function("MatrixMulKernel")

# .gpudata is the device pointer of a GPU array
matrixmul(a_gpu.gpudata, b_gpu.gpudata, c_gpu.gpudata,
          block=(MATRIX_SIZE, MATRIX_SIZE, 1))

for title, matrix in (("A", a_gpu), ("B", b_gpu), ("C", c_gpu)):
    print("-" * 80)
    print("Matrix %s (GPU):" % title)
    print(matrix.get())
print("-" * 80)
print(np.allclose(c_cpu, c_gpu.get(), atol=1e-5))
