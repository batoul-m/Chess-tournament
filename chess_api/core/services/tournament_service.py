from sqlalchemy.orm import Session
from core.models.tournament_player import TournamentPlayer

def add_player_to_tournament(db: Session, tournament_id: int, player_id: int):
    link = TournamentPlayer(
        tournament_id=tournament_id,
        player_id=player_id
    )
    db.add(link)
    db.commit()
    return link