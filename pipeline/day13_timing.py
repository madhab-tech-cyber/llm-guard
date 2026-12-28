"""stage timing."""
import time
def timed(fn):
    t=time.perf_counter(); r=fn(); return r,(time.perf_counter()-t)*1000
