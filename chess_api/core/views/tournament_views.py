from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from core.db import SessionLocal
from core.models.tournament import Tournament
from core.schemas.tournament_schema import TournamentSchema
from core.services.tournament_service import add_player_to_tournament


@api_view(["GET", "POST"])
def list_create_tournaments(request):
    db = SessionLocal()
    schema = TournamentSchema()

    try:
        if request.method == "GET":
            tournaments = db.query(Tournament).all()
            return Response(schema.dump(tournaments, many=True))

        if request.method == "POST":
            data = schema.load(request.data)

            tournament = Tournament(**data)
            db.add(tournament)
            db.commit()
            db.refresh(tournament)

            return Response(
                schema.dump(tournament),
                status=status.HTTP_201_CREATED
            )

    finally:
        db.close()


@api_view(["POST"])
def add_player(request, tournament_id):
    db = SessionLocal()

    try:
        player_id = request.data.get("player_id")
        if not player_id:
            return Response(
                {"error": "player_id is required"},
                status=status.HTTP_400_BAD_REQUEST
            )

        link = add_player_to_tournament(db, tournament_id, int(player_id))

        return Response({
            "tournament_id": link.tournament_id,
            "player_id": link.player_id
        })

    finally:
        db.close()