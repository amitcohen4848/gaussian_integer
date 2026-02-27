from db import SessionLocal
from models import User, Playlist, PlaylistTrack, Track,GenerationSession
from services.music_service import create_music_from_primes


def seed():
    with SessionLocal() as session:
        session.query(PlaylistTrack).delete()
        session.query(Track).delete()
        session.query(Playlist).delete()
        session.query(GenerationSession).delete()
        session.query(User).delete()
        session.commit()

    with SessionLocal() as session:

        # 1️⃣ Create Users
        user1 = User(
            username="amit",
            password="1234",
            email="amit@example.com"
        )

        user2 = User(
            username="noa",
            password="1234",
            email="noa@example.com"
        )

        session.add_all([user1, user2])
        session.commit()

        session.refresh(user1)
        session.refresh(user2)

    # 2️⃣ Generate Music Sessions (uses your service layer)
    track1 = create_music_from_primes(user1.id, [5,17,25])
    track2 = create_music_from_primes(user2.id, [13,97])

    # 3️⃣ Create Playlist for user1
    with SessionLocal() as session:

        playlist = Playlist(
            user_id=user1.id,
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