from sqlalchemy import Column, Integer, String, ForeignKey, DateTime
from datetime import datetime
from core.db import Base

class Tournament(Base):
    __tablename__ = "tournaments"

    id = Column(Integer, primary_key=True)
    club_id = Column(Integer, ForeignKey("clubs.id"), nullable=False)
    name = Column(String(255), nullable=False)
    year = Column(Integer, nullable=False)
    start_date = Column(DateTime, default=datetime.utcnow)