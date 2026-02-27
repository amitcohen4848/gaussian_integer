import numpy as np
from scipy.io.wavfile import write
from audio_engine import generate_prime_wave
from drums import generate_kick
from mixer import mix_signals

sample_rate = 44100
duration = 10

t = np.linspace(0, duration, int(sample_rate * duration), endpoint=False)

numbers = [
    (2,1),
    (3,2),
    (5,4),
    (7,2),
    (8,3),
    (10,3),
]

# Stereo
signal_left = np.zeros_like(t)
signal_right = np.zeros_like(t)

for idx, (a,b) in enumerate(numbers):
    wave = generate_prime_wave(t, a, b)

    if idx == 0:
        signal_left += wave
    elif idx == 1:
        signal_left += 0.5 * wave
        signal_right += 0.5 * wave
    else:
        signal_right += wave

signal = np.vstack((signal_left, signal_right)).T

kick = generate_kick(t)
signal = mix_signals(signal, kick)

audio = np.int16(signal * 32767)

write("three_primes_sound.wav", sample_rate, audio)