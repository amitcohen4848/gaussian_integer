from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from db import SessionLocal
from models import UserPersonalInfo


def get_user_personal_info(user_id: int) -> UserPersonalInfo | None:
    with SessionLocal() as session:
        stmt = select(UserPersonalInfo).where(
            UserPersonalInfo.user_id == user_id
        )
        result = session.execute(stmt)
        return result.scalar_one_or_none()

def get_all_user_personal_info() -> list[UserPersonalInfo]:
    with SessionLocal() as session:
        stmt = select(UserPersonalInfo).order_by(UserPersonalInfo.id)
        result = session.execute(stmt)
        return result.scalars().all()


def create_user_personal_info(
    user_id: int,
    first_name: str,
    last_name: str,
    country: str,
    city: str | None = None,
    sex: str | None = None
) -> UserPersonalInfo | None:

    with SessionLocal() as session:
        try:
            info = UserPersonalInfo(
                user_id=user_id,
                first_name=first_name,
                last_name=last_name,
                country=country,
                city=city,
                sex=sex
            )

            session.add(info)
            session.commit()
            session.refresh(info)

            return info

        except IntegrityError:
            session.rollback()
            return None

def update_user_personal_info(
    user_id: int,
    first_name: str | None = None,
    last_name: str | None = None,
    country: str | None = None,
    city: str | None = None,
    sex: str | None = None
) -> UserPersonalInfo | None:

    with SessionLocal() as session:
        stmt = select(UserPersonalInfo).where(
            UserPersonalInfo.user_id == user_id
        )
        result = session.execute(stmt)
        info = result.scalar_one_or_none()

        if info is None:
            return None

        if first_name is not None:
            info.first_name = first_name
        if last_name is not None:
            info.last_name = last_name
        if country is not None:
            info.country = country
        if city is not None:
            info.city = city
        if sex is not None:
            info.sex = sex

        session.commit()
        session.refresh(info)

        return info

def delete_user_personal_info(user_id: int) -> bool:
    with SessionLocal() as session:
        stmt = select(UserPersonalInfo).where(
            UserPersonalInfo.user_id == user_id
        )
        result = session.execute(stmt)
        info = result.scalar_one_or_none()

        if info is None:
            return False

        session.delete(info)
        session.commit()

        return True
