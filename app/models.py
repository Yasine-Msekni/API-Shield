from sqlalchemy import String , Text , ForeignKey , UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column
from app.database import Base
class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(
        String(50), unique=True, nullable=False
    )
    email: Mapped[str] = mapped_column(
        String(255), unique=True, nullable=False
    )
    hashed_password: Mapped[str] = mapped_column(
        String(255), nullable=False
    )
class Note(Base):
    __tablename__ = "notes"
    __table_args__=(UniqueConstraint("owner_id","content",name="unique_note_owner_content"),)
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(
        String(200), nullable=False
    )
    content: Mapped[str] = mapped_column(
        Text, nullable=False
    )
    owner_id: Mapped[int] =  mapped_column(
        ForeignKey("users.id"), nullable=False
    )
