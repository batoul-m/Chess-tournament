from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from core.db import SessionLocal
from core.schemas.match_schema import MatchSchema
from core.services.match_service import create_match


@api_view(["POST"])
def create_match_view(request, tournament_id):
    db = SessionLocal()
    schema = MatchSchema()

    try:
        data = schema.load(request.data)

        match = create_match(
            db,
            tournament_id,
            data["player1_id"],
            data["player2_id"]
        )

        return Response(
            schema.dump(match),
            status=status.HTTP_201_CREATED
        )

    finally:
        db.close()