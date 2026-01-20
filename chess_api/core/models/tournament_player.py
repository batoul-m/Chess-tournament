from sqlalchemy import Column, ForeignKey, Integer, DateTime
from datetime import datetime
from core.db import Base

class TournamentPlayer(Base):
    __tablename__ = "tournament_players"

    tournament_id = Column(Integer, ForeignKey("tournaments.id"), primary_key=True)
    player_id = Column(Integer, ForeignKey("players.id"), primary_key=True)
    joined_at = Column(DateTime, default=datetime.utcnow)