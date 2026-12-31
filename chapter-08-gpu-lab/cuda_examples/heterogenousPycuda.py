"""Recipe: Heterogeneous programming. Double a 5 x 5 matrix on the GPU."""
import numpy
import pycuda.autoinit  # noqa: F401  (picks a GPU and creates a context)
import pycuda.driver as cuda
from pycuda.compiler import SourceModule

# 1. Data on the host, in single precision
a = numpy.random.randn(5, 5).astype(numpy.float32)

# 2. Allocate memory on the device and copy the matrix to it
a_gpu = cuda.mem_alloc(a.nbytes)
cuda.memcpy_htod(a_gpu, a)

# The kernel is written in C. On the device the matrix is one long row, so the
# index is column + row * 5.
mod = SourceModule("""
__global__ void doubles_matrix(float *a)
{
    int idx = threadIdx.x + threadIdx.y * 5;
    a[idx] *= 2;
}
""")
func = mod.get_function("doubles_matrix")

# 3. Run one block of 5 x 5 = 25 threads, one for each element
func(a_gpu, block=(5, 5, 1))

# 4. Copy the result back to the host
a_doubled = numpy.empty_like(a)
cuda.memcpy_dtoh(a_doubled, a_gpu)

# 5. Release the device memory
a_gpu.free()

print("ORIGINAL MATRIX")
print(a)
print("DOUBLED MATRIX AFTER PyCUDA EXECUTION")
print(a_doubled)
print("Matches the CPU:", numpy.allclose(a * 2, a_doubled))
