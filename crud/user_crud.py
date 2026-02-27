from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from db import SessionLocal
from models import User


def get_user_by_id(user_id: int) -> User | None:
    session = SessionLocal()
    try:
        stmt = select(User).where(User.id == user_id)
        result = session.execute(stmt)
        user = result.scalar_one_or_none()

        # returns User object OR None
        return user

    finally:
        session.close()

def get_user_by_username(username: str) -> User | None:
    with SessionLocal() as session:
        stmt = select(User).where(User.username == username)
        result = session.execute(stmt)
        return result.scalar_one_or_none()

def get_all_users() -> list:
    # No need Try/Expect, worst case return empty arr
    with SessionLocal() as session:
        stmt = select(User).order_by(User.id)
        result = session.execute(stmt)
        users = result.scalars().all()
        return users

def create_user(username: str, email: str) -> User | None:
    with SessionLocal() as session:
        try:
            user = User(
                username=username,
                email=email
            )

            session.add(user)
            session.commit()
            session.refresh(user)

            return user

        except IntegrityError:
            session.rollback()
            return None

def update_user(user_id: int, new_username: str | None = None, new_email: str | None = None) -> User | None:
    with SessionLocal() as session:
        user = session.query(User).filter(User.id == user_id).first()

        if user is None:
            return None

        if new_username is not None:
            user.username = new_username

        if new_email is not None:
            user.email = new_email

        session.commit()
        session.refresh(user)

        return user

def delete_user(user_id: int) -> bool:
    with SessionLocal() as session:
        user = session.query(User).filter(User.id == user_id).first()

        if user is None:
            return False

        session.delete(user)
        session.commit()

        return True

