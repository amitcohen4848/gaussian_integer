from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from db import SessionLocal
from models import Track, GenerationSession


def get_track_by_id(track_id: int) -> Track | None:
    with SessionLocal() as session:
        stmt = select(Track).where(Track.id == track_id)
        result = session.execute(stmt)
        return result.scalar_one_or_none()

def get_tracks_by_session_id(session_id: int) -> list[Track]:
    with SessionLocal() as session:
        stmt = select(Track).where(
            Track.generation_session_id == session_id
        )
        result = session.execute(stmt)
        return result.scalars().all()

def get_tracks_by_user_id(user_id: int) -> list[Track]:
    with SessionLocal() as session:
        stmt = (
            select(Track)
            .join(GenerationSession)
            .where(GenerationSession.user_id == user_id)
        )
        result = session.execute(stmt)
        return result.scalars().all()

def create_track(
    generation_session_id: int,
    title: str,
    file_path: str,
    duration: int | None = None,
    tempo: int | None = None,
) -> Track | None:

    with SessionLocal() as session:

        gen_session = session.get(GenerationSession, generation_session_id)
        if gen_session is None:
            return None

        try:
            track = Track(
                generation_session_id=generation_session_id,
                title=title,
                file_path=file_path
            )

            if duration is not None:
                track.duration = duration

            if tempo is not None:
                track.tempo = tempo

            session.add(track)
            session.commit()
            session.refresh(track)

            return track

        except IntegrityError:
            session.rollback()
            return None

def update_track(
    track_id: int,
    new_title: str | None = None,
    new_duration: int | None = None,
    new_tempo: int | None = None
) -> Track | None:

    with SessionLocal() as session:

        track = session.get(Track, track_id)

        if track is None:
            return None

        if new_title is not None:
            track.title = new_title

        if new_duration is not None:
            track.duration = new_duration

        if new_tempo is not None:
            track.tempo = new_tempo

        session.commit()
        session.refresh(track)

        return track


def delete_track(track_id: int) -> bool:
    with SessionLocal() as session:

        track = session.get(Track, track_id)

        if track is None:
            return False

        session.delete(track)
        session.commit()

        return True