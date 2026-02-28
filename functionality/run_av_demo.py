from functionality.music_generator import generate_music_from_primes
from functionality.visual_engine import animate_primes

if __name__ == "__main__":

    primes = [13, 29, 5]

    result = generate_music_from_primes(
        primes,
        "demo_output.wav"
    )

    print("Audio generated.")

    animate_primes(
        result["prime_data"],
        result["signal"],
        result["sample_rate"]
    )