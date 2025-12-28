from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from core.db import SessionLocal
from core.models.player import Player
from core.schemas.player_schema import PlayerSchema
from core.services.player_service import transfer_player


@api_view(["GET", "POST"])
def list_create_players(request):
    db = SessionLocal()
    schema = PlayerSchema()

    try:
        if request.method == "GET":
            players = db.query(Player).all()
            return Response(schema.dump(players, many=True))

        if request.method == "POST":
            data = schema.load(request.data)

            player = Player(
                full_name=data["full_name"],
                rating=data.get("rating")
            )
            db.add(player)
            db.commit()
            db.refresh(player)

            return Response(
                schema.dump(player),
                status=status.HTTP_201_CREATED
            )

    finally:
        db.close()


@api_view(["POST"])
def transfer_player_view(request, player_id):
    db = SessionLocal()

    try:
        new_club_id = request.data.get("new_club_id")
        if not new_club_id:
            return Response(
                {"error": "new_club_id is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        membership = transfer_player(db, player_id, int(new_club_id))

        return Response({
            "player_id": player_id,
            "club_id": membership.club_id
        })

    finally:
        db.close()