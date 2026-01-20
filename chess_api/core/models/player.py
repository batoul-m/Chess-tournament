from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from core.db import Base

class Player(Base):
    __tablename__ = "players"

    id = Column(Integer, primary_key=True)
    full_name = Column(String(255), nullable=False)
    rating = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)