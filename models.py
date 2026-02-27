import datetime
from sqlalchemy import Column, Integer, String, ForeignKey,DateTime
from sqlalchemy.dialects.postgresql import ARRAY
from sqlalchemy.orm import relationship
from db import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    username = Column(String(100), nullable=False, unique=True)
    password = Column(String(100), nullable=False)
    email = Column(String(200), nullable=False, unique=True)

    # Each user can make playlists
    playlists = relationship("Playlist", back_populates="user")

    # Each User can create many generation Sessions
    generation_sessions = relationship("GenerationSession", back_populates="user")


    # 1:1 relationship
    personal_info = relationship(
        "UserPersonalInfo",
        back_populates="user",
        uselist=False,
        cascade="all, delete-orphan"
    )

    def __repr__(self):
        return f"<User(id={self.id}, name='{self.username}', email='{self.email}')>"



class Track(Base):
    __tablename__ = "tracks"

    id = Column(Integer, primary_key=True)
    title = Column(String(70), nullable=False)
    duration = Column(Integer, nullable=False, default=10)
    tempo = Column(Integer, nullable=False,default=120)
    file_path = Column(String, nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.now)
    generation_session_id = Column(Integer, ForeignKey("generation_sessions.id"))

    # Playlists Connected to Tracks
    playlist_tracks = relationship("PlaylistTrack", back_populates="track")
    generation_session = relationship("GenerationSession", back_populates="tracks")







class Playlist(Base):
    __tablename__ = "playlists"

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    name = Column(String(50), nullable=False)
    created_at = Column(DateTime, default=datetime.datetime.now)

    user = relationship("User", back_populates="playlists")
    playlist_tracks = relationship("PlaylistTrack", back_populates="playlist")


class PlaylistTrack(Base):
    # Many to Many, playlist can contain many tacks
    __tablename__ = "playlist_tracks"

    playlist_id = Column(Integer, ForeignKey("playlists.id", ondelete="CASCADE"),primary_key=True)
    track_id = Column(Integer, ForeignKey("tracks.id"), primary_key=True)

    playlist = relationship("Playlist", back_populates="playlist_tracks")
    track = relationship("Track", back_populates="playlist_tracks")


class GenerationSession(Base):
    __tablename__ = "generation_sessions"

    # users
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"))

    # Math
    prime_numbers = Column(ARRAY(Integer))

    # Defaultive
    base_freq = Column(Integer, nullable=False, default = 150)
    created_at = Column(DateTime, default=datetime.datetime.now)

    # relations
    user = relationship("User", back_populates="generation_sessions")
    tracks = relationship("Track", back_populates="generation_session")


class UserPersonalInfo(Base):
    __tablename__ = "user_personal_info"

    id = Column(Integer, primary_key=True)

    user_id = Column(
        Integer,
        ForeignKey("users.id"),
        nullable=False,
        unique=True
    )

    first_name = Column(String(70), nullable=False)
    last_name = Column(String(70), nullable=False)
    country = Column(String(150), nullable=False)
    city = Column(String(150))
    sex = Column(String(10))

    user = relationship("User", back_populates="personal_info")

    def __repr__(self):
        return f"<UserPersonalInfo(user_id={self.user_id}, name='{self.first_name} {self.last_name}')>"