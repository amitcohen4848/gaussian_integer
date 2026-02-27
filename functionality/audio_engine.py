import numpy as np


def generate_prime_wave(t, a, b):

    theta0 = np.arctan2(b, a)
    p = a*a + b*b

    base_note = 55
    scale = [0, 3, 7, 10]

    index = abs(a) % len(scale)
    octave = abs(b) % 2

    midi_note = base_note + scale[index] + 12 * octave
    freq = 440 * 2 ** ((midi_note - 69) / 12)

    mod_depth = 0.15 * abs(b)
    mod_rate = 1.5 + 0.15 * abs(a)

    vibrato = mod_depth * np.sin(
        2 * np.pi * mod_rate * t + theta0
    )

    amplitude = 0.08 * np.log(p + 1)

    wave = amplitude * np.sin(
        2 * np.pi * (freq + vibrato) * t + theta0
    )

    return wave