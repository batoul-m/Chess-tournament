from django.http import JsonResponse
from core.db import SessionLocal
from core.models.club import Club
from core.schemas.club_schema import ClubSchema

def list_create_clubs(request):
    db = SessionLocal()
    schema = ClubSchema()

    if request.method == "GET":
        clubs = db.query(Club).all()
        return JsonResponse(schema.dump(clubs, many=True), safe=False)

    if request.method == "POST":
        data = schema.load(request.POST)
        club = Club(**data)
        db.add(club)
        db.commit()
        return JsonResponse(schema.dump(club), status=201)