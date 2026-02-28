import numpy as np
import math

def complex_to_polar(a, b):
    r = np.sqrt(a*a + b*b)
    theta = np.arctan2(b, a)
    return r, theta

def gaussian_integer(p):
    if p == 2:
        return complex(1, 1)

    if p % 4 != 1:
        return None

    limit = int(math.sqrt(p)) + 1
    for a in range(1, limit):
        for b in range(a, limit):
            if a*a + b*b == p:
                return complex(a, b)
    return None

