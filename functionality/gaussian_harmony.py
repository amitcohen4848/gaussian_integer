import numpy as np

scales = {
    0: np.array([0,2,4,5,7,9,11]),
    1: np.array([0,2,3,5,7,8,10]),
    2: np.array([0,1,3,5,7,8,10]),
    3: np.array([0,2,4,6,7,9,11])
}

def choose_scale(norm):
    scale_id = (norm // 4) % 4
    return scales[scale_id]

def choose_key(theta):
    return 57 + int((theta / np.pi) * 6)

def choose_octave(r):
    return int(np.log2(r + 1)) % 3

def choose_pan(theta):
    return (np.sin(theta) + 1) / 2

def choose_chord_class(norm):
    if norm < 40:
        return 0      # tonic
    elif norm < 120:
        return 3      # subdominant
    else:
        return 4      # dominant