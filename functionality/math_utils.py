import numpy as np

def gaussian_integer(prime_number: int):
    if prime_number == 2:
        return complex(1, 1)

    if prime_number % 4 != 1:
        return None

    end = int(prime_number**0.5) + 1
    for i in range(1, end):
        for j in range(i, end):
            if i*i + j*j == prime_number:
                return complex(i, j)
    return None


def complex_to_polar(a, b):
    r = np.sqrt(a*a + b*b)
    theta = np.arctan2(b, a)
    return r, theta