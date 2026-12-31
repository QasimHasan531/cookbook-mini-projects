"""Performance measures from "Evaluating the performance of a parallel program"."""


def speedup(serial_time, parallel_time):
    """S = Ts / Tp. S = p is ideal, S < p is usual, S > p is superlinear."""
    return serial_time / parallel_time


def efficiency(speed_up, processors):
    """E = S / p. E = 1 means every processor did useful work all the time."""
    return speed_up / processors


def amdahl(parallel_fraction, processors):
    """Best speedup for a FIXED amount of work: 1 / ((1 - P) + P / N)."""
    serial_fraction = 1 - parallel_fraction
    return 1 / (serial_fraction + parallel_fraction / processors)


def gustafson(serial_fraction, processors):
    """Speedup when the work GROWS with the processors: S = N - a * (N - 1)."""
    return processors - serial_fraction * (processors - 1)
