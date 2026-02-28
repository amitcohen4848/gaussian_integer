import numpy as np

def generate_note(t, freq, duration):
    envelope = np.exp(-3 * t / duration)

    wave = (
        np.sin(2*np.pi*freq*t) +
        0.5*np.sin(2*np.pi*2*freq*t)
    )

    return 0.3 * envelope * wave