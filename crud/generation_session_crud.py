from sqlalchemy.exc import IntegrityError
from sqlalchemy import select
from db import SessionLocal
from models import GenerationSession, User


def create_generation_session(
    user_id: int,
    prime_number: int
) -> GenerationSession | None:

    with SessionLocal() as session:

        user = session.get(User, user_id)
        if user is None:
            return None

        try:
            gen = GenerationSession(
                user_id=user_id,
                prime_number=prime_number
            )

            session.add(gen)
            session.commit()
            session.refresh(gen)

            return gen

        except IntegrityError:
            session.rollback()
            return None


def get_generation_session_by_id(session_id: int):
    with SessionLocal() as session:
        stmt = select(GenerationSession).where(
            GenerationSession.id == session_id
        )
        result = session.execute(stmt)
        return result.scalar_one_or_none()


def get_sessions_by_user_id(user_id: int):
    with SessionLocal() as session:
        stmt = select(GenerationSession).where(
            GenerationSession.user_id == user_id
        )
        result = session.execute(stmt)
        return result.scalars().all()


def update_generation_session(
    session_id: int,
    new_prime:int
):

    with SessionLocal() as session:

        gen = session.get(GenerationSession, session_id)

        if gen is None:
            return None

        if new_prime is not None:
            gen.prime_number = new_prime


        session.commit()
        session.refresh(gen)

        return gen


def delete_generation_session(session_id: int) -> bool:
    # I Dont allow delete -> Design Choose.
    return False