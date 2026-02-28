import os
import subprocess
from datetime import datetime

from config import STATIC_DIR, ANIMATE_DIR, MP4_DIR
from functionality.music_generator import generate_music_from_primes
from functionality.visual_engine import render_animation


def merge_audio_video(video_path, audio_path, final_path):

    cmd = [
        "ffmpeg",
        "-y",
        "-i", video_path,
        "-i", audio_path,
        "-c:v", "copy",
        "-c:a", "aac",
        final_path
    ]

    subprocess.run(cmd, check=True)
    return final_path


def create_music_visual_session(user_id, prime_list):

    os.makedirs(STATIC_DIR, exist_ok=True)
    os.makedirs(ANIMATE_DIR, exist_ok=True)
    os.makedirs(MP4_DIR, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    wav_path = os.path.join(STATIC_DIR, f"{user_id}_{timestamp}.wav")
    temp_video = os.path.join(ANIMATE_DIR, f"{user_id}_{timestamp}.mp4")
    final_video = os.path.join(MP4_DIR, f"{user_id}_{timestamp}.mp4")

    # 1️⃣ Generate audio
    result = generate_music_from_primes(prime_list, wav_path)

    # 2️⃣ Render silent animation
    render_animation(
        result["prime_data"],
        result["signal"],
        result["sample_rate"],
        temp_video
    )

    try:
        merge_audio_video(temp_video, wav_path, final_video)
    finally:
        if os.path.exists(temp_video):
            os.remove(temp_video)

    return {
        "audio": wav_path,
        "video": final_video
    }
