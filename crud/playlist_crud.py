from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from db import SessionLocal
from models import Playlist,User

def get_playlist_by_id(playlist_id: int) ->  Playlist| None:
    with SessionLocal() as session:
        stmt = select(Playlist).where(Playlist.id == playlist_id)
        result = session.execute(stmt)
        playlist = result.scalar_one_or_none()

        # returns Playlist object OR None
        return playlist

def get_playlist_by_user_id(user_id: int) -> list[Playlist]:
    with SessionLocal() as session:
        stmt = select(Playlist).where(Playlist.user_id == user_id)
        result = session.execute(stmt)
        return result.scalars().all()


def create_playlist(
    user_id: int,
    name: str
) -> Playlist | None:

    with SessionLocal() as session:

        # Validate user exists
        user = session.get(User, user_id)
        if user is None:
            return None

        try:
            playlist = Playlist(
                user_id=user_id,
                name=name
            )

            session.add(playlist)
            session.commit()
            session.refresh(playlist)

            return playlist

        except IntegrityError:
            session.rollback()
            return None

def update_playlist(playlist_id: int, new_name: str | None = None) -> Playlist | None:
    with SessionLocal() as session:

        playlist = session.get(Playlist, playlist_id)

        if playlist is None:
            return None

        if new_name is not None:
            playlist.name = new_name

        session.commit()
        session.refresh(playlist)

        return playlist


def delete_playlist(playlist_id: int) -> bool:
    with SessionLocal() as session:

        playlist = session.get(Playlist, playlist_id)

        if playlist is None:
            return False

        session.delete(playlist)
        session.commit()

        return True
