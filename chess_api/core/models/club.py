from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from core.db import Base

class Club(Base):
    __tablename__ = "clubs"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    city = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
