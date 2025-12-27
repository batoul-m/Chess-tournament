from sqlalchemy.orm import Session
from core.models.match import Match

def create_match(db: Session, tournament_id: int, p1: int, p2: int):
    if p1 == p2:
        raise ValueError("Players must be different")

    match = Match(
        tournament_id=tournament_id,
        player1_id=p1,
        player2_id=p2,
        status="scheduled"
    )
    db.add(match)
    db.commit()
    return match