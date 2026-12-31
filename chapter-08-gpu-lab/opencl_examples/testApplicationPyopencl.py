"""Recipe: Evaluating PyOpenCL applications. Time the CPU against the device.

Usage:  python testApplicationPyopencl.py [repeats]

Each element is deliberately added `repeats` times to create enough work.
"""
import sys
from time import time

import numpy as np
import numpy.linalg as la
import pyopencl as cl

import deviceInfoPyopencl as device_info

SIZE = 10000
REPEATS = 10000  # the book's value; the CPU test then takes a long time


def test_cpu_vector_sum(a, b, repeats):
    c_cpu = np.empty_like(a)
    cpu_start_time = time()
    for i in range(SIZE):
        for _ in range(repeats):
            c_cpu[i] = a[i] + b[i]
    print("CPU Time: {0} s".format(time() - cpu_start_time))
    return c_cpu


def test_gpu_vector_sum(a, b, repeats):
    _, device = device_info.choose_device()
    context = cl.Context([device])
    # Profiling lets us measure the time spent in the kernel
    queue = cl.CommandQueue(
        context, properties=cl.command_queue_properties.PROFILING_ENABLE)

    mf = cl.mem_flags
    a_buffer = cl.Buffer(context, mf.READ_ONLY | mf.COPY_HOST_PTR, hostbuf=a)
    b_buffer = cl.Buffer(context, mf.READ_ONLY | mf.COPY_HOST_PTR, hostbuf=b)
    c_buffer = cl.Buffer(context, mf.WRITE_ONLY, b.nbytes)

    program = cl.Program(context, """
    __kernel void sum(__global const float *a,
                      __global const float *b,
                      __global float *c)
    {
        int i = get_global_id(0);
        int j;
        for (j = 0; j < %d; j++) {
            c[i] = a[i] + b[i];
        }
    }
    """ % repeats).build()

    gpu_start_time = time()
    event = program.sum(queue, a.shape, None, a_buffer, b_buffer, c_buffer)
    event.wait()
    elapsed = 1e-9 * (event.profile.end - event.profile.start)  # nanoseconds
    print("GPU Kernel evaluation Time: {0} s".format(elapsed))

    c_gpu = np.empty_like(a)
    cl.enqueue_copy(queue, c_gpu, c_buffer).wait()
    print("GPU Time: {0} s".format(time() - gpu_start_time))
    return c_gpu


if __name__ == "__main__":
    repeats = int(sys.argv[1]) if len(sys.argv) > 1 else REPEATS
    a = np.random.rand(SIZE).astype(np.float32)
    b = np.random.rand(SIZE).astype(np.float32)

    device_info.print_device_info()
    cpu_result = test_cpu_vector_sum(a, b, repeats)
    gpu_result = test_gpu_vector_sum(a, b, repeats)
    assert la.norm(cpu_result - gpu_result) < 1e-5
