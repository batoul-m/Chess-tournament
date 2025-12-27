from datetime import datetime
from sqlalchemy.orm import session
from core.models.club_membership import ClubMembership
from core.models.tournament_player import TournamentPlayer

def transfer_player(db: Session, player_id: int, new_club_id: int):
    active = db.query(ClubMembership).filter(
        ClubMembership.player_id == player_id,
        ClubMembership.end_date.is_(None)
    ).first()

    if active:
        active.end_date = datetime.utcnow()

    new_membership = ClubMembership(
        player_id = player_id,
        club_id = new_club_id,
        start_date = datetime.utcnow()
    )
    db.add(new_membership)
    db.commit()
    return new_membership


def get_player_tournaments(db: Session, player_id: int):
    return db.query(TournamentPlayer).filter(
        TournamentPlayer.player_id == player_id
    ).all()