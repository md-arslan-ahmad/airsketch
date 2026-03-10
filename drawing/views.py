"""
AirSketch Drawing API Views
──────────────────────────
GET    /api/drawings/          → Saari drawings ki list
POST   /api/drawings/save/     → Naya drawing save karo (base64)
GET    /api/drawings/<id>/     → Ek drawing ka detail
DELETE /api/drawings/<id>/     → Drawing delete karo

GET    /api/sessions/          → Sessions list
POST   /api/sessions/start/    → Naya session shuru karo
PATCH  /api/sessions/<id>/end/ → Session khatam karo

GET    /api/stats/             → Overall stats
"""

import base64
import uuid
import io
import os

from django.utils import timezone
from django.http  import JsonResponse
from django.conf  import settings

from rest_framework          import status
from rest_framework.decorators import api_view
from rest_framework.response   import Response

from .models       import Drawing, DrawingSession
from .serializers  import (
    DrawingSerializer, DrawingListSerializer,
    DrawingSessionSerializer, SaveDrawingSerializer
)


# ─────────────────────────────────────────
#  DRAWINGS
# ─────────────────────────────────────────

@api_view(['GET'])
def drawing_list(request):
    """Saari saved drawings ki gallery"""
    drawings = Drawing.objects.all()
    serializer = DrawingListSerializer(drawings, many=True, context={'request': request})
    return Response({
        'count':    drawings.count(),
        'drawings': serializer.data,
    })


@api_view(['POST'])
def save_drawing(request):
    """
    Frontend canvas ka base64 PNG save karo.
    Body: { title, image_data (base64), stroke_color }
    """
    serializer = SaveDrawingSerializer(data=request.data)
    if not serializer.is_valid():
        return Response({'error': serializer.errors}, status=status.HTTP_400_BAD_REQUEST)

    data = serializer.validated_data

    # Base64 → file
    try:
        img_b64 = data['image_data']
        # "data:image/png;base64,XXXX" ya sirf "XXXX"
        if ',' in img_b64:
            img_b64 = img_b64.split(',')[1]

        img_bytes = base64.b64decode(img_b64)
        filename  = f"drawing_{uuid.uuid4().hex[:8]}.png"

        # Django ImageField ke saath save karne ke liye
        from django.core.files.base import ContentFile

        drawing = Drawing(
            title        = data.get('title', 'Untitled Sketch'),
            stroke_color = data.get('stroke_color', '#00f5c4'),
            image_data   = data['image_data'],   # Base64 bhi store karo
        )
        drawing.image.save(filename, ContentFile(img_bytes), save=True)

        return Response({
            'message':   'Drawing save ho gayi! ✦',
            'drawing_id': str(drawing.id),
            'image_url':  request.build_absolute_uri(drawing.image.url) if drawing.image else None,
        }, status=status.HTTP_201_CREATED)

    except Exception as e:
        return Response(
            {'error': f'Image save karne mein problem: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(['GET', 'DELETE'])
def drawing_detail(request, pk):
    """Ek drawing ka detail ya delete"""
    try:
        drawing = Drawing.objects.get(id=pk)
    except Drawing.DoesNotExist:
        return Response({'error': 'Drawing nahi mili'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = DrawingSerializer(drawing, context={'request': request})
        return Response(serializer.data)

    elif request.method == 'DELETE':
        # Image file bhi delete karo
        if drawing.image:
            try:
                if os.path.isfile(drawing.image.path):
                    os.remove(drawing.image.path)
            except Exception:
                pass
        drawing.delete()
        return Response({'message': 'Drawing delete ho gayi'}, status=status.HTTP_204_NO_CONTENT)


# ─────────────────────────────────────────
#  SESSIONS
# ─────────────────────────────────────────

@api_view(['GET'])
def session_list(request):
    """Saare drawing sessions"""
    sessions = DrawingSession.objects.all()[:20]
    serializer = DrawingSessionSerializer(sessions, many=True)
    return Response({'sessions': serializer.data})


@api_view(['POST'])
def start_session(request):
    """Naya drawing session shuru karo"""
    session = DrawingSession.objects.create(status='active')
    serializer = DrawingSessionSerializer(session)
    return Response({
        'message':    'Session shuru ho gaya ✦',
        'session':    serializer.data,
    }, status=status.HTTP_201_CREATED)


@api_view(['PATCH'])
def end_session(request, session_id):
    """Session khatam karo, strokes + duration save karo"""
    try:
        session = DrawingSession.objects.get(session_id=session_id)
    except DrawingSession.DoesNotExist:
        return Response({'error': 'Session nahi mila'}, status=status.HTTP_404_NOT_FOUND)

    session.status        = request.data.get('status', 'completed')
    session.strokes_count = request.data.get('strokes_count', 0)
    session.duration_sec  = request.data.get('duration_sec', 0)
    session.ended_at      = timezone.now()
    session.save()

    return Response({
        'message': 'Session save ho gaya',
        'session': DrawingSessionSerializer(session).data,
    })


# ─────────────────────────────────────────
#  STATS
# ─────────────────────────────────────────

@api_view(['GET'])
def stats(request):
    """Overall app statistics"""
    total_drawings = Drawing.objects.count()
    total_sessions = DrawingSession.objects.count()
    completed      = DrawingSession.objects.filter(status='completed').count()
    avg_strokes    = 0

    sessions_with_strokes = DrawingSession.objects.filter(strokes_count__gt=0)
    if sessions_with_strokes.exists():
        total_strokes = sum(s.strokes_count for s in sessions_with_strokes)
        avg_strokes   = round(total_strokes / sessions_with_strokes.count(), 1)

    return Response({
        'total_drawings':    total_drawings,
        'total_sessions':    total_sessions,
        'completed_sessions': completed,
        'avg_strokes_per_session': avg_strokes,
    })
