from datetime import datetime
from sqlalchemy import String, Text, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


# Base class — every model inherits from this
# Think of it as saying "everything below this is a database table"
class Base(DeclarativeBase):
    pass


# This Python class = one table called "messages" in PostgreSQL
class Message(Base):
    __tablename__ = "messages"

    # id: auto-incrementing number, unique for each message
    id: Mapped[int] = mapped_column(primary_key=True)

    # username: who sent the message, max 50 characters
    username: Mapped[str] = mapped_column(String(50))

    # content: the actual message text, no character limit
    content: Mapped[str] = mapped_column(Text)

    # created_at: timestamp, automatically set when message is created
    created_at: Mapped[datetime] = mapped_column(
        DateTime, default=datetime.utcnow
    )