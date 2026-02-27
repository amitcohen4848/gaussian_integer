import numpy as np

def generate_kick(t, BPM=120):
    kick = np.zeros_like(t)

    kick_interval = 60 / BPM
    kick_duration = 0.24

    phase = np.mod(t, kick_interval)
    hit = phase < kick_duration

    freq_k = 180 * np.exp(-30 * phase[hit])
    envelope = np.exp(-12 * phase[hit])

    body = envelope * np.sin(2 * np.pi * freq_k * phase[hit])
    click = 2.0 * np.exp(-600 * phase[hit])

    kick_vals = body + click

    kick_indices = np.where(hit)[0]
    kick[kick_indices] = kick_vals

    return kick