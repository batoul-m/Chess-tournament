from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from core.db import SessionLocal
from core.models.club import Club
from core.schemas.club_schema import ClubSchema


@api_view(["GET", "POST"])
def list_create_clubs(request):
    db = SessionLocal()
    schema = ClubSchema()

    try:
        if request.method == "GET":
            clubs = db.query(Club).all()
            return Response(schema.dump(clubs, many=True))

        if request.method == "POST":
            data = schema.load(request.data)

            club = Club(**data)
            db.add(club)
            db.commit()
            db.refresh(club)

            return Response(
                schema.dump(club),
                status=status.HTTP_201_CREATED
            )

    finally:
        db.close()
