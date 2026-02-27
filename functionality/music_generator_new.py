import numpy as np
from scipy.io.wavfile import write
from functionality.audio_engine import generate_prime_wave
from functionality.drums import generate_kick
from functionality.mixer import mix_signals
from functionality.math_utils import gaussian_integer

sample_rate = 44100
internal_duration = 15  # build extra 5 seconds
export_start_time = 5.0
export_duration = 10


def generate_music_from_primes(prime_list: list[int], filename: str):

    # Full internal timeline
    t = np.linspace(0, internal_duration,
                    int(sample_rate * internal_duration),
                    endpoint=False)

    signal = np.zeros((len(t), 2))

    # ----------------------------
    # SYNTH (STARTS IMMEDIATELY)
    # ----------------------------
    for p in prime_list:

        z = gaussian_integer(p)
        if z is None:
            continue

        a = int(z.real)
        b = int(z.imag)

        theta0 = np.arctan2(b, a)
        pan = (np.sin(theta0) + 1) / 2

        wave = generate_prime_wave(t, a, b)

        signal[:, 0] += wave * (1 - pan)
        signal[:, 1] += wave * pan

    # ----------------------------
    # KICK STARTS AT 5s + 4 BEATS
    # ----------------------------
    kick = generate_kick(t)

    kick_start_time = 10.0
    kick_delay_samples = int(sample_rate * kick_start_time)

    delayed_kick = np.zeros_like(kick)
    delayed_kick[kick_delay_samples:] = kick[:-kick_delay_samples]

    signal = mix_signals(signal, delayed_kick)

    # ----------------------------
    # EXPORT ONLY [5s : 15s]
    # ----------------------------
    export_start_sample = int(sample_rate * export_start_time)
    export_end_sample = export_start_sample + int(sample_rate * export_duration)

    signal = signal[export_start_sample:export_end_sample]

    # Normalize
    max_val = np.max(np.abs(signal))
    if max_val > 0:
        signal = signal / max_val

    audio = np.int16(signal * 32767)
    write(filename, sample_rate, audio)
    return True