from sqlalchemy import select,func
from sqlalchemy.orm import Session
from db import SessionLocal
from models import User, UserPersonalInfo, GenerationSession,Playlist, Track, PlaylistTrack



# Short aliases
u = User
ui = UserPersonalInfo
t = Track
gs = GenerationSession


# Query NO.1 - 1:1
def users_with_personal_info(session: Session):

    stmt = (
        select(
            u.username.label("Username"),
            u.email.label("Email"),
            ui.country.label("Country"),
            (ui.first_name + ' ' + ui.last_name).label("Full Name"),
            ui.sex.label("Sex")
        )
        .join(ui, u.id == ui.user_id)
    )

    return session.execute(stmt).mappings().all()

# Query NO.2
def tracks_by_users(session: Session):

    stmt = (
        select(
            u.username.label("Username"),
            func.count(t.id).label("Total Tracks")
        )
        .join(gs, u.id == gs.user_id, isouter=True)
        .join(t, gs.id == t.generation_session_id, isouter=True)
        .group_by(u.id, u.username)
    )

    return session.execute(stmt).mappings().all()



def amount_tracks(session: Session, user_id: int):

    stmt = (
        select(
            User.username.label("Username"),
            (UserPersonalInfo.first_name + ' ' + UserPersonalInfo.last_name)
                .label("Full Name"),
            func.count(Track.id).label("Total Tracks")
        )
        .join(UserPersonalInfo, User.id == UserPersonalInfo.user_id)
        .join(GenerationSession, User.id == GenerationSession.user_id, isouter=True)
        .join(Track, GenerationSession.id == Track.generation_session_id, isouter=True)
        .where(User.id == user_id)
        .group_by(
            User.username,
            UserPersonalInfo.first_name,
            UserPersonalInfo.last_name
        )
    )

    return session.execute(stmt).mappings().all()

def most_used_primes(session: Session):

    # Unnest the ARRAY column
    prime = func.unnest(GenerationSession.prime_numbers).label("prime")

    stmt = (
        select(
            prime,
            func.count().label("Usage Count")
        )
        .select_from(GenerationSession)
        .group_by(prime)
        .order_by(func.count().desc())
        .limit(5)
    )

    return session.execute(stmt).mappings().all()


def count_tracks_per_playlist(session: Session):

    stmt = (
        select(
            Playlist.name.label("Playlist"),
            func.count(PlaylistTrack.track_id).label("Total Tracks")
        )
        .join(PlaylistTrack, Playlist.id == PlaylistTrack.playlist_id, isouter=True)
        .group_by(Playlist.id, Playlist.name)
    )

    return session.execute(stmt).mappings().all()
