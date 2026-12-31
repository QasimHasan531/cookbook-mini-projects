"""Recipe: Dealing with PyCUDA. Check the installation and list NVIDIA GPUs."""
import pycuda.driver as drv

drv.init()  # must come before any other driver call

print("%d device(s) found." % drv.Device.count())
for ordinal in range(drv.Device.count()):
    dev = drv.Device(ordinal)
    print("Device #%d: %s" % (ordinal, dev.name()))
    print("Compute Capability: %d.%d" % dev.compute_capability())
    print("Total Memory: %s KB" % (dev.total_memory() // 1024))
