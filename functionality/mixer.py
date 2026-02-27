import numpy as np

def mix_signals(signal, kick):

    # mild ducking
    duck = 1 - 0.3 * np.abs(kick)
    signal *= duck[:, None]

    # reasonable kick level
    signal[:, 0] += 0.7 * kick
    signal[:, 1] += 0.7 * kick

    # very gentle soft clip
    signal = np.tanh(signal * 1.1)

    return signal