from django.http import JsonResponse
from core.db import SessionLocal
from core.models.tournament import Tournament
from core.schemas.tournament_schema import TournamentSchema
from core.services.tournament_service import add_player_to_tournament

def list_create_tournaments(request):
    db = SessionLocal()
    schema = TournamentSchema()

    if request.method == "GET":
        tournaments = db.query(Tournament).all()
        return JsonResponse(schema.dump(tournaments, many=True), safe=False)

    if request.method == "POST":
        data = schema.load(request.POST)
        tournament = Tournament(**data)
        db.add(tournament)
        db.commit()
        return JsonResponse(schema.dump(tournament), status=201)


def add_player(request, tournament_id):
    db = SessionLocal()
    player_id = int(request.POST["player_id"])
    link = add_player_to_tournament(db, tournament_id, player_id)
    return JsonResponse({
        "tournament_id": link.tournament_id,
        "player_id": link.player_id
    })