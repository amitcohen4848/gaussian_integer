from functionality.music_generator import generate_music_from_primes
from functionality.visual_engine import animate_primes

result = generate_music_from_primes([13, 29], "out.wav")

animate_primes(
    result["prime_data"],
    result["signal"],
    result["sample_rate"]
)