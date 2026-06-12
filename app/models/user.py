from app.database import Base
from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String


class User(Base):
    __tablename__ = "users"
    id : Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )
    name : Mapped[str] =  mapped_column(String(50))
    email : Mapped[str] = mapped_column(
        unique=True
    )
    gender : Mapped[str]
    age : Mapped[int]
