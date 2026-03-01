from db import SessionLocal
from models import User, Playlist, PlaylistTrack, Track,GenerationSession, UserPersonalInfo
from services.music_service import create_music_from_primes


def seed():
    with SessionLocal() as session:
        session.query(PlaylistTrack).delete()
        session.query(Track).delete()
        session.query(Playlist).delete()
        session.query(GenerationSession).delete()
        session.query(UserPersonalInfo).delete()  # ← add this
        session.query(User).delete()
        session.commit()

    with SessionLocal() as session:

        # 1️⃣ Create Users
        user1 = User(
            username="amit",
            email="amit@example.com"
        )

        user2 = User(
            username="noa",
            email="noa@example.com"
        )

        session.add_all([user1, user2])
        session.commit()

        session.refresh(user1)
        session.refresh(user2)

        user1_id = user1.id
        user2_id = user2.id

        user1.personal_info = UserPersonalInfo(
            user_id=user1_id,
            first_name="amit",
            last_name="cohen",
            country="Israel",
            sex="Male"
        )

        user2.personal_info = UserPersonalInfo(
            user_id=user2_id,
            first_name="noa",
            last_name="shalom",
            country="United Kingdom",
            sex="Female"
        )

        session.commit()

    # 2️⃣ Generate Music Sessions (uses your service layer)
    track1 = create_music_from_primes(user1_id, [5,13,29])
    track2 = create_music_from_primes(user2_id, [5,17,61])

    # 3️⃣ Create Playlist for user1
    with SessionLocal() as session:

        playlist = Playlist(
            user_id=user1_id,
            name="Prime Beats"
        )

        session.add(playlist)
        session.commit()
        session.refresh(playlist)

        # Reload tracks inside this session scope
        t1 = session.get(Track, track1.id)
        t2 = session.get(Track, track2.id)

        # 4️⃣ Add tracks to playlist (bridge table)
        pt1 = PlaylistTrack(
            playlist_id=playlist.id,
            track_id=t1.id
        )

        pt2 = PlaylistTrack(
            playlist_id=playlist.id,
            track_id=t2.id
        )

        session.add_all([pt1, pt2])
        session.commit()

    print("Seed completed successfully.")


if __name__ == "__main__":
    seed()