from sqlalchemy import Column, Integer, ForeignKey, String, Float, DateTime
from datetime import datetime
from core.db import Base

class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True)
    tournament_id = Column(Integer, ForeignKey("tournaments.id"))
    player1_id = Column(Integer, ForeignKey("players.id"))
    player2_id = Column(Integer, ForeignKey("players.id"))
    status = Column(String(50))
    result = Column(String(50))
    player1_score = Column(Float)
    player2_score = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)