from db import SessionLocal
from models import PlaylistTrack, Playlist, Track
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select


def add_track_to_playlist(playlist_id: int, track_id: int) -> bool:
    with SessionLocal() as session:

        # Check playlist exists
        playlist = session.get(Playlist, playlist_id)
        if playlist is None:
            return False

        # Validate track exists
        track = session.get(Track, track_id)
        if track is None:
            return False

        # Validation relation does exist
        existing = session.get(
            PlaylistTrack,
            {"playlist_id": playlist_id, "track_id": track_id}
        )
        if existing:
            return False

        try:
            pt = PlaylistTrack(
                playlist_id=playlist_id,
                track_id=track_id
            )

            session.add(pt)
            session.commit()

            return True

        except IntegrityError:
            session.rollback()
            return False


def remove_track_from_playlist(playlist_id: int, track_id: int) -> bool:
    with SessionLocal() as session:

        existing = session.get(
            PlaylistTrack,
            {"playlist_id": playlist_id, "track_id": track_id}
        )

        if existing is None:
            return False

        session.delete(existing)
        session.commit()

        return True

def get_tracks_in_playlist(playlist_id: int) -> list[Track] | None:
    with SessionLocal() as session:

        playlist = session.get(Playlist, playlist_id)
        if playlist is None:
            return None

        stmt = (
            select(Track)
            .join(PlaylistTrack)
            .where(PlaylistTrack.playlist_id == playlist_id)
        )

        result = session.execute(stmt)

        return result.scalars().all()
