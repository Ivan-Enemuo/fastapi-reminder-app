from sqlalchemy import Boolean, Column, Date, Integer, String, Text

from database import Base


class Reminder(Base):
    __tablename__ = "reminder"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    completed = Column(Boolean, default=False, nullable=False)
    due_date = Column(Date, nullable=True)
