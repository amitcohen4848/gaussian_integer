import numpy as np


def generate_prime_wave(t, a, b):

    theta0 = np.arctan2(b, a)
    p = a*a + b*b

    # very subtle register bias
    if p < 20:
        base_note = 52  # slightly lower
    elif p > 60:
        base_note = 58  # slightly higher
    else:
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

    amplitude = 0.18 * np.log(p + 1)

    # subtle energy tilt
    if p < 20:
        amplitude *= 1.1  # bass slightly stronger
    elif p > 60:
        amplitude *= 0.9  # highs slightly softer


    wave = amplitude * np.sin(
        2 * np.pi * (freq + vibrato) * t + theta0
    )

    return wave