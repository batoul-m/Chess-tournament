from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime
from core.db import Base

class Club(Base):
    __tablename__ = "clubs"

    id = Column(Integer, primary_key=True)
    name = Column(String(255), nullable=False, unique=True)
    city = Column(String(255))
    created_at = Column(DateTime, default=datetime.utcnow)