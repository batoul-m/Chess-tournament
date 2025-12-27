from django.http import JsonResponse
from core.db import SessionLocal
from core.schemas.match_schema import MatchSchema
from core.services.match_service import create_match

def create_match_view(request, tournament_id):
    db = SessionLocal()
    schema = MatchSchema()
    data = schema.load(request.POST)

    match = create_match(
        db,
        tournament_id,
        data["player1_id"],
        data["player2_id"]
    )

    return JsonResponse(schema.dump(match), status=201)