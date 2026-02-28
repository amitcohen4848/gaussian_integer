from datetime import datetime
import os
from sqlalchemy.orm import Session
from db import SessionLocal

from models import GenerationSession, Track
from functionality.music_generator import generate_music_from_primes
from functionality.visual_engine import render_animation
from services.mp4_service import merge_audio_video
from config import STATIC_DIR, ANIMATE_DIR, MP4_DIR


def create_music_visual_session(user_id: int, prime_list: list[int]):

    os.makedirs(STATIC_DIR, exist_ok=True)
    os.makedirs(ANIMATE_DIR, exist_ok=True)
    os.makedirs(MP4_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    wav_path = os.path.join(STATIC_DIR, f"{user_id}_{timestamp}.wav")
    temp_video = os.path.join(ANIMATE_DIR, f"{user_id}_{timestamp}.mp4")
    final_video = os.path.join(MP4_DIR, f"{user_id}_{timestamp}.mp4")

    with SessionLocal() as session:

        # ----------------------------------
        # 1️⃣ Create Generation Session
        # ----------------------------------
        gen_session = GenerationSession(
            user_id=user_id,
            prime_numbers=prime_list
        )

        session.add(gen_session)
        session.commit()
        session.refresh(gen_session)

        # ----------------------------------
        # 2️⃣ Generate Audio
        # ----------------------------------
        result = generate_music_from_primes(prime_list, wav_path)

        # ----------------------------------
        # 3️⃣ Render Silent Animation
        # ----------------------------------
        render_animation(
            result["prime_data"],
            result["signal"],
            result["sample_rate"],
            temp_video
        )

        # ----------------------------------
        # 4️⃣ Merge Audio + Animation
        # ----------------------------------
        merge_audio_video(temp_video, wav_path, final_video)

        if os.path.exists(temp_video):
            os.remove(temp_video)

        # ----------------------------------
        # 5️⃣ Create Track Linked To Session
        # ----------------------------------
        track = Track(
            title=f"Session {gen_session.id}",
            duration=16,
            tempo=120,
            file_path=f"/static/media/{os.path.basename(wav_path)}",
            generation_session_id=gen_session.id
        )

        session.add(track)
        session.commit()
        session.refresh(track)

        wav_filename = os.path.basename(wav_path)
        video_filename = os.path.basename(final_video)

        audio_rel = f"/static/media/{wav_filename}"
        video_rel = f"/static/mp4/{video_filename}"

        return {
            "audio_rel": audio_rel,
            "audio_abs": wav_path,
            "video_rel": video_rel,
            "video_abs": final_video,
            "track_id": track.id
        }