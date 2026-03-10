from django.contrib import admin
from .models import Drawing, DrawingSession


@admin.register(Drawing)
class DrawingAdmin(admin.ModelAdmin):
    list_display  = ['title', 'stroke_color', 'created_at']
    list_filter   = ['stroke_color', 'created_at']
    search_fields = ['title']
    readonly_fields = ['id', 'created_at', 'updated_at']
    ordering      = ['-created_at']


@admin.register(DrawingSession)
class DrawingSessionAdmin(admin.ModelAdmin):
    list_display = ['session_id', 'status', 'strokes_count', 'duration_sec', 'started_at']
    list_filter  = ['status']
    ordering     = ['-started_at']
