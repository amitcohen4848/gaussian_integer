import numpy as np

scales = {
    0: np.array([0,2,4,5,7,9,11]),      # Major (Ionian)
    1: np.array([0,2,3,5,7,8,10]),      # Natural Minor (Aeolian)
    2: np.array([0,2,3,5,7,9,10]),      # Dorian
    3: np.array([0,2,4,6,7,9,11]),      # Lydian
    4: np.array([0,2,4,5,7,9,10]),      # Mixolydian
    5: np.array([0,1,3,5,7,8,10]),      # Phrygian
    6: np.array([0,3,5,6,7,10]),        # Minor Pentatonic
    7: np.array([0,2,4,6,8,10])         # Whole Tone
}

def choose_scale(norm):
    if norm <= 1:
        return scales[0]

    scale_id = int(np.log2(norm) * 2) % len(scales)
    return scales[scale_id]

def choose_key(theta):
    return 57 + int((theta / np.pi) * 6)

def choose_octave(r):
    return int(np.log2(r + 1) % 3)

def choose_pan(theta):
    return (np.sin(theta) + 1) / 2

def choose_chord_class(norm):
    if norm < 40:
        return 0      # tonic
    elif norm < 120:
        return 3      # subdominant
    else:
        return 4      # dominant

def choose_chord_indices(norm):
    if norm < 50:
        return [0, 2, 4]       # triad
    elif norm < 150:
        return [0, 2, 4, 6]    # seventh chord
    else:
        return [0, 3, 5]       # suspended feel