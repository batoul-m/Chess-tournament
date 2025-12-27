from django.http import JsonResponse
from core.db import SessionLocal
from core.models.player import Player
from core.schemas.player_schema import PlayerSchema
from core.services.player_service import transfer_player

def list_create_players(request):
    db = SessionLocal()
    schema = PlayerSchema()

    if request.method == "GET":
        players = db.query(Player).all()
        return JsonResponse(schema.dump(players, many=True), safe=False)

    if request.method == "POST":
        data = schema.load(request.POST)
        player = Player(
            full_name=data["full_name"],
            rating=data.get("rating")
        )
        db.add(player)
        db.commit()
        return JsonResponse(schema.dump(player), status=201)


def transfer_player_view(request, player_id):
    db = SessionLocal()
    new_club_id = int(request.POST["new_club_id"])
    membership = transfer_player(db, player_id, new_club_id)

    return JsonResponse({
        "player_id": player_id,
        "club_id": membership.club_id
    })