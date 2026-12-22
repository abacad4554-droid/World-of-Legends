from datetime import datetime
from sqlalchemy import BigInteger, Boolean, DateTime, ForeignKey, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .database import Base

class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True, index=True)
    username: Mapped[str | None] = mapped_column(String(64), nullable=True)
    first_name: Mapped[str] = mapped_column(String(128), default="")
    last_name: Mapped[str] = mapped_column(String(128), default="")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    country: Mapped["PlayerCountry | None"] = relationship(back_populates="user", uselist=False)

class Country(Base):
    __tablename__ = "countries"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String(2), unique=True, index=True)
    name_en: Mapped[str] = mapped_column(String(100))
    name_fa: Mapped[str] = mapped_column(String(100))
    capital: Mapped[str] = mapped_column(String(100))
    flag: Mapped[str] = mapped_column(String(8))
    selectable: Mapped[bool] = mapped_column(Boolean, default=True)
    player_country: Mapped["PlayerCountry | None"] = relationship(back_populates="country", uselist=False)

class PlayerCountry(Base):
    __tablename__ = "player_countries"
    __table_args__ = (UniqueConstraint("user_id", name="uq_one_country_per_user"),
                      UniqueConstraint("country_id", name="uq_one_player_per_country"))
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), index=True)
    country_id: Mapped[int] = mapped_column(ForeignKey("countries.id"), index=True)
    treasury: Mapped[int] = mapped_column(BigInteger, default=100_000)
    oil: Mapped[int] = mapped_column(BigInteger, default=1_000)
    steel: Mapped[int] = mapped_column(BigInteger, default=1_000)
    food: Mapped[int] = mapped_column(BigInteger, default=1_000)
    energy: Mapped[int] = mapped_column(BigInteger, default=1_000)
    technology: Mapped[int] = mapped_column(BigInteger, default=0)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    user: Mapped[User] = relationship(back_populates="country")
    country: Mapped[Country] = relationship(back_populates="player_country")
