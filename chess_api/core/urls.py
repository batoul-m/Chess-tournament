from django.urls import path
from core.views.club_views import list_create_clubs
from core.views.player_views import list_create_players, transfer_player_view
from core.views.tournament_views import list_create_tournaments, add_player
from core.views.match_views import create_match_view

urlpatterns = [
    path("clubs", list_create_clubs),
    path("players", list_create_players),
    path("players/<int:player_id>/transfer", transfer_player_view),
    path("tournaments", list_create_tournaments),
    path("tournaments/<int:tournament_id>/players", add_player),
    path("tournaments/<int:tournament_id>/matches", create_match_view),
]