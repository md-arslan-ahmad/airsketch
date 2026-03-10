# AirSketch — Django + MediaPipe Hand Tracking

Draw in the air with your hand! Real-time hand tracking via MediaPipe + Django REST backend.
Select colours with your hand OR mouse — hover over a colour for 1 second to select it.

## Quick Setup

    pip install -r requirements.txt
    python manage.py makemigrations
    python manage.py migrate
    python manage.py runserver
    # Open: http://127.0.0.1:8000/

## Gestures

    1 finger (index)          → Draw
    2 fingers (peace sign)    → Lift pen / Pause
    Open hand (5 fingers)     → Erase
    Hover finger on colour 1s → Select that colour

## Colour Selection

Works two ways:
  - Mouse: Click on a colour dot, OR just hover over it for 1 second
  - Hand: Move your index finger over a colour dot and hold for 1 second

## API Endpoints

    GET    /api/drawings/           List all drawings
    POST   /api/drawings/save/      Save a drawing (base64 PNG)
    DELETE /api/drawings/<id>/      Delete a drawing
    POST   /api/sessions/start/     Start a session
    PATCH  /api/sessions/<id>/end/  End a session
    GET    /api/stats/              App statistics

## Admin Panel

    python manage.py createsuperuser
    http://127.0.0.1:8000/admin/
