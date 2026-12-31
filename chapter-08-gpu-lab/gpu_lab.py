"""GPU Lab: run any of the Chapter 8 examples.

Usage:  python gpu_lab.py <example | opencl | numba | cuda>
"""
import os
import subprocess
import sys

EXAMPLES = {
    "cl-info": "opencl_examples/deviceInfoPyopencl.py",
    "cl-sum": "opencl_examples/vectorSumPyopencl.py",
    "cl-elementwise": "opencl_examples/elementwisePyopencl.py",
    "cl-timing": "opencl_examples/testApplicationPyopencl.py",
    "numba-matmul": "numba_examples/matMulNumba.py",
    "numba-reduce": "numba_examples/reduceNumba.py",
    "cuda-info": "cuda_examples/dealingWithPycuda.py",
    "cuda-double": "cuda_examples/heterogenousPycuda.py",
    "cuda-matmul": "cuda_examples/memManagementPycuda.py",
    "cuda-elementwise": "cuda_examples/elementwisePycuda.py",
}
# group name -> prefix of the example names
GROUPS = {"opencl": "cl-", "numba": "numba-", "cuda": "cuda-"}


def run(name):
    print(f"\n=== {name} ===", flush=True)
    folder = os.path.dirname(os.path.abspath(__file__))
    subprocess.run([sys.executable, os.path.join(folder, EXAMPLES[name])])


if __name__ == "__main__":
    choice = sys.argv[1] if len(sys.argv) == 2 else ""
    if choice in EXAMPLES:
        run(choice)
    elif choice in GROUPS:
        for example in EXAMPLES:
            if example.startswith(GROUPS[choice]):
                run(example)
    else:
        print(__doc__)
        print("Examples:", ", ".join(EXAMPLES))
