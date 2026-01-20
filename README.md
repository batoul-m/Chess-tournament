# Chess Tournament API

A RESTful backend API for managing chess clubs, players, tournaments, and matches.

This project was built as a backend training task using **Django**, **Django REST Framework (DRF)**, **SQLAlchemy**, **MySQL**, and **Marshmallow**.


## Features

- Create and manage chess clubs
- Register players and assign them to clubs
- Enforce one-club-per-player rule
- Create and manage tournaments
- Add players to tournaments
- Create matches between tournament players
- Update and retrieve match results
- RESTful API design


## Tech Stack

- **Backend Framework:** Django
- **API Layer:** Django REST Framework (DRF)
- **ORM:** SQLAlchemy
- **Database:** MySQL
- **Serialization:** Marshmallow
- **Version Control:** Git & GitHub


# API Endpoints Overview
Clubs

GET /clubs/ – List all chess clubs

POST /clubs/ – Create a new chess club

GET /clubs/{id}/ – Get club details

GET /clubs/{id}/players/ – List club players

GET /clubs/{id}/tournaments/ – List tournaments hosted by club

Players

GET /players/ – List all players

POST /players/ – Register a new player

POST /players/{id}/transfer/ – Transfer player to another club

GET /players/{id}/tournaments/ – Player tournament history

Tournaments

GET /tournaments/ – List tournaments (filterable by year)

POST /tournaments/ – Create a tournament

POST /tournaments/{id}/players/ – Add player to tournament

GET /tournaments/{id}/players/ – List tournament players

GET /tournaments/{id}/matches/ – List tournament matches

Matches

POST /matches/ – Create a match

GET /matches/{id}/ – Get match details

PATCH /matches/{id}/ – Update match result

## Project Structure

chess_api/
│
├── chess_api/

│   ├── settings.py

│   ├── urls.py

│   └── wsgi.py

│

├── core/

│   ├── db.py            # SQLAlchemy database configuration

│   ├── models/          # SQLAlchemy models

│   ├── schemas/         # Marshmallow schemas

│   ├── services/        # Business logic layer

│   ├── views/           # DRF-based API views

│   ├── urls.py          # App-level routes

│   └── tests.py

│

├── manage.py

└── README.md

## Installation & Setup

Clone the repository and install dependencies:

```bash
git clone https://github.com/batoul-m/chess-tournament-api.git
cd chess_api
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```
Environment Variables

Create a .env file in the project root and configure the database connection:
```bash
DB_NAME=chess_db
DB_USER=root
DB_PASSWORD=123456789
DB_HOST=localhost
DB_PORT=3306
```
Run the Server

Apply database migrations and start the development server:
```bash
python manage.py migrate
python manage.py runserver
```

The API will be available at:
```bash
http://127.0.0.1:8000/
```
