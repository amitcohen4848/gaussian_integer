import numpy as np
from scipy.io.wavfile import write

def export_wav(filename, signal, sample_rate):
    write(filename, sample_rate,
          (signal * 32767).astype(np.int16))