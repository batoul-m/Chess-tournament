from sqlalchemy import Column, ForeignKey, Integer, DateTime
from datetime import datetime
from core.db import Base

class ClubMembership(Base):
    __tablename__ = "club_memberships"

    id = Column(Integer, primary_key=True)
    club_id = Column(Integer, ForeignKey("clubs.id"), nullable=False)
    player_id = Column(Integer, ForeignKey("players.id"), nullable=False)
    start_date = Column(DateTime, default=datetime.utcnow)
    end_date = Column(DateTime, nullable=True)