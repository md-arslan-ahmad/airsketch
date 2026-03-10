from django.urls import path
from . import views

urlpatterns = [
    # Drawings
    path('drawings/',           views.drawing_list,   name='drawing-list'),
    path('drawings/save/',      views.save_drawing,   name='drawing-save'),
    path('drawings/<uuid:pk>/', views.drawing_detail, name='drawing-detail'),

    # Sessions
    path('sessions/',                        views.session_list,  name='session-list'),
    path('sessions/start/',                  views.start_session, name='session-start'),
    path('sessions/<uuid:session_id>/end/',  views.end_session,   name='session-end'),

    # Stats
    path('stats/', views.stats, name='stats'),
]
