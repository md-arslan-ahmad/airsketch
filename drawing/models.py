from django.db import models
from django.utils import timezone
import uuid


class Drawing(models.Model):
    """
    Ek saved drawing ka model.
    User apna Air Sketch drawing save kar sakta hai — image file + metadata.
    """
    id          = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    title       = models.CharField(max_length=200, default='Untitled Sketch')
    image       = models.ImageField(upload_to='drawings/%Y/%m/%d/', blank=True, null=True)
    image_data  = models.TextField(blank=True)   # Base64 fallback
    stroke_color= models.CharField(max_length=20, default='#00f5c4')
    created_at  = models.DateTimeField(default=timezone.now)
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Drawing'
        verbose_name_plural = 'Drawings'

    def __str__(self):
        return f"{self.title} — {self.created_at.strftime('%d %b %Y %H:%M')}"


class DrawingSession(models.Model):
    """
    Ek drawing session ka log — kitni baar use kiya, kitna time liya.
    """
    STATUS_CHOICES = [
        ('active',    'Active'),
        ('completed', 'Completed'),
        ('abandoned', 'Abandoned'),
    ]

    session_id   = models.UUIDField(default=uuid.uuid4, unique=True)
    status       = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    strokes_count= models.PositiveIntegerField(default=0)
    duration_sec = models.PositiveIntegerField(default=0)
    started_at   = models.DateTimeField(default=timezone.now)
    ended_at     = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['-started_at']

    def __str__(self):
        return f"Session {self.session_id} — {self.status}"
