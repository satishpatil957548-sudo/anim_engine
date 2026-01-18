import numpy as np
def interpolate(start, end, t):
    return start + (1-t)*(end - start)