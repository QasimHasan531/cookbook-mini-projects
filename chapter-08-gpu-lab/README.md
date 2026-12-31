# Chapter 8: Heterogeneous Computing

Mini-project: **GPU Lab**

> This code has not been run or tested yet. The expected output below comes from
> the cookbook and from reading the code.

## Project objective

Send small calculations from the CPU to another processor, and check the results
against the CPU.

## Concepts covered

- **Heterogeneous computing:** different processors working together. The CPU is
  the **host**; GPUs and other coprocessors are **devices** with their own memory.
- **GPU architecture:** many streaming multiprocessors, each running many light
  threads.
- **Kernel:** a C-like function run on the device by many threads at once, each
  using its index to pick its data.
- **Program flow:** prepare data on the host, copy it to the device, run the
  kernel, copy the result back, release memory.
- **CUDA memory:** registers, shared, constant and global memory.
- **CUDA** works on NVIDIA GPUs only. **OpenCL** is an open standard that works
  on GPUs and CPUs from many makers. In OpenCL you create a platform, device,
  context, command queue, buffers, program and kernel.
- **Numba:** compiles Python functions to fast machine code at run time.

## Cookbook code snippets implemented

| Recipe | File | Menu name |
|--------|------|-----------|
| Dealing with PyCUDA | `cuda_examples/dealingWithPycuda.py` | `cuda-info` |
| Heterogeneous programming | `cuda_examples/heterogenousPycuda.py` | `cuda-double` |
| Memory management | `cuda_examples/memManagementPycuda.py` | `cuda-matmul` |
| PyCUDA element-wise | `cuda_examples/elementwisePycuda.py` | `cuda-elementwise` |
| Introducing PyOpenCL | `opencl_examples/deviceInfoPyopencl.py` | `cl-info` |
| Building applications | `opencl_examples/vectorSumPyopencl.py` | `cl-sum` |
| Element-wise expressions | `opencl_examples/elementwisePyopencl.py` | `cl-elementwise` |
| Evaluating applications | `opencl_examples/testApplicationPyopencl.py` | `cl-timing` |
| Numba `guvectorize` | `numba_examples/matMulNumba.py` | `numba-matmul` |
| Numba reduction | `numba_examples/reduceNumba.py` | `numba-reduce` |

## Changes from the book

- **Doubling kernel:** the index uses `* 5`, the width of the matrix. The book's
  `* 4` gets some elements wrong. Import names and the kernel name are also made
  consistent.
- **Integer types:** vectors are converted to `int32` to match the kernels'
  `int`.
- **Device choice:** a GPU is picked automatically instead of the book's fixed
  platform number, which fails on computers with one platform.
- **PyOpenCL calls:** the public `enqueue_copy` replaces private functions.
- **PyCUDA element-wise:** the book's listing is incomplete; it now copies the
  vectors to the GPU first.
- **Numba reduction:** the book uses `@cuda.reduce`, which needs an NVIDIA GPU
  and which current Numba may no longer provide. `@vectorize` with `.reduce()`
  shows the same idea on the CPU.
- **Timing:** the number of repeats can be given on the command line.

## Project structure

```text
chapter-08-gpu-lab/
├── README.md
├── gpu_lab.py
├── requirements.txt
├── requirements-cuda.txt
├── cuda_examples/
├── opencl_examples/
└── numba_examples/
```

## Setup instructions

For OpenCL and Numba:

```powershell
pip install -r requirements.txt
```

OpenCL also needs a driver, which normally comes with the graphics driver.

For CUDA you need an NVIDIA GPU, the
[CUDA Toolkit](https://developer.nvidia.com/cuda-downloads), a C++ compiler
(Visual Studio Build Tools on Windows), and then:

```powershell
pip install -r requirements-cuda.txt
```

GPU libraries often lag behind new Python releases. If installation fails, try
an older Python version or Anaconda, as the book does.

## How to run the project

Run these from inside this folder.

```powershell
python gpu_lab.py cl-info
```

```powershell
python gpu_lab.py numba
```

```powershell
python gpu_lab.py opencl
```

```powershell
python gpu_lab.py cuda
```

`cl-elementwise` may ask you to choose a device. The full timing test makes the
CPU do 100 million additions in Python; for a shorter run:

```powershell
python opencl_examples/testApplicationPyopencl.py 100
```

## Expected output

Device names, random numbers and times depend on your computer.

- `cl-info`, `cuda-info`: the name, memory and other details of each device.
- `cl-sum`, `cl-elementwise`, `cuda-elementwise`: two vectors and their sum.
- `cuda-double`: the matrix, its double, then `Matches the CPU: True`.
- `cuda-matmul`: matrices A, B and C, then `True`.
- `cl-timing`: the CPU time and the device time. The device is usually much
  faster for the full test.
- `numba-matmul`: two 10 x 10 matrices and their product, then
  `Matches NumPy: True`.
- `numba-reduce`: `result = 50005000`.
