import os
from datetime import datetime
from db import SessionLocal
from models import GenerationSession, Track, User
from functionality.music_generator import generate_music_from_primes
from functionality.visual_engine import animate_primes
from config import STATIC_DIR

AUDIO_FOLDER = STATIC_DIR


def create_music_from_primes(user_id: int, prime_list: list[int]):

    os.makedirs(AUDIO_FOLDER, exist_ok=True)

    with SessionLocal() as session:

        # Validate user
        user = session.get(User, user_id)
        if user is None:
            return None

        # Create generation session
        gen = GenerationSession(
            user_id=user_id,
            prime_numbers=prime_list
        )

        session.add(gen)
        session.commit()
        session.refresh(gen)

        # Create filename
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        file_name = f"session_{gen.id}_{timestamp}.wav"

        absolute_path = os.path.join(AUDIO_FOLDER, file_name)
        relative_path = os.path.join("static", "media", file_name)

        # 🎵 Generate WAV (ONLY ONCE)
        generate_music_from_primes(prime_list, absolute_path)

        # Create track row
        track = Track(
            title=f"Session {gen.id}",
            duration=16,   # match generator duration
            tempo=120,
            file_path=relative_path,
            generation_session_id=gen.id
        )

        session.add(track)
        session.commit()
        session.refresh(track)

        return track
