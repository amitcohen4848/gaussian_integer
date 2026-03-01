import numpy as np
from collections import OrderedDict
from functionality.math_utils import gaussian_integer
from functionality.gaussian_harmony import (
    choose_scale,
    choose_key,
    choose_octave,
    choose_pan,
    choose_chord_indices
)
from functionality.synthesis_engine import generate_note
from functionality.export_engine import export_wav


def generate_music_from_primes(prime_list, filename):

    sample_rate = 44100
    total_duration = 16
    bar_duration = 2.0
    notes_per_bar = 4
    note_duration = bar_duration / notes_per_bar

    total_samples = int(sample_rate * total_duration)
    signal = np.zeros((total_samples, 2))

    # ----------------------------------------
    # 1️⃣ Build prime metadata ONCE (ordered)
    # ----------------------------------------
    unique_primes = list(dict.fromkeys(prime_list))  # preserves order

    prime_data = []

    for p in unique_primes:

        z = gaussian_integer(p)
        if z is None:
            continue

        a = int(z.real)
        b = int(z.imag)

        norm = a*a + b*b
        r = abs(z)
        theta = np.angle(z)

        scale = choose_scale(norm)
        midi_base = choose_key(theta)
        octave = choose_octave(r)
        pan = choose_pan(theta)

        base_degree = 0
        midi_note_base = midi_base + scale[base_degree] + 12 * octave
        base_freq = 440 * 2 ** ((midi_note_base - 69) / 12)

        prime_data.append({
            "prime": p,
            "r": r,
            "theta": theta,
            "freq": base_freq,
            "pan": pan
        })

    # ----------------------------------------
    # 2️⃣ Playback Loop
    # ----------------------------------------
    current_time = 0

    while current_time < total_duration:

        for pdata in prime_data:

            r = pdata["r"]
            theta = pdata["theta"]
            freq_base = pdata["freq"]
            pan = pdata["pan"]
            p = pdata["prime"]

            scale = choose_scale(int(r*r))
            midi_base = choose_key(theta)
            octave = choose_octave(r)

            for step in range(notes_per_bar):

                norm = int(r * r)  # since r = |z|
                chord_indices = choose_chord_indices(norm)

                degree = chord_indices[step % len(chord_indices)]
                octave = choose_octave(r)
                midi_note = midi_base + scale[degree] + 12 * octave
                freq = 440 * 2 ** ((midi_note - 69) / 12)

                t_note = np.linspace(
                    0,
                    note_duration,
                    int(sample_rate * note_duration),
                    endpoint=False
                )

                note = generate_note(t_note, freq, note_duration)

                start = int(current_time * sample_rate)
                end = start + len(note)

                if end > total_samples:
                    break

                signal[start:end, 0] += note * (1 - pan)
                signal[start:end, 1] += note * pan

                current_time += note_duration

            if current_time >= total_duration:
                break

    # Normalize
    max_val = np.max(np.abs(signal))
    if max_val > 0:
        signal /= max_val

    export_wav(filename, signal, sample_rate)

    return {
        "signal": signal,
        "sample_rate": sample_rate,
        "prime_data": prime_data
    }