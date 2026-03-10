from rest_framework import serializers
from .models import Drawing, DrawingSession


class DrawingSerializer(serializers.ModelSerializer):
    """Drawing ka full serializer"""
    image_url = serializers.SerializerMethodField()

    class Meta:
        model  = Drawing
        fields = [
            'id', 'title', 'image', 'image_url',
            'image_data', 'stroke_color',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None


class DrawingListSerializer(serializers.ModelSerializer):
    """Gallery ke liye lightweight serializer (image_data nahi include)"""
    image_url = serializers.SerializerMethodField()

    class Meta:
        model  = Drawing
        fields = ['id', 'title', 'image_url', 'stroke_color', 'created_at']

    def get_image_url(self, obj):
        request = self.context.get('request')
        if obj.image and request:
            return request.build_absolute_uri(obj.image.url)
        return None


class DrawingSessionSerializer(serializers.ModelSerializer):
    class Meta:
        model  = DrawingSession
        fields = [
            'session_id', 'status', 'strokes_count',
            'duration_sec', 'started_at', 'ended_at'
        ]
        read_only_fields = ['session_id', 'started_at']


class SaveDrawingSerializer(serializers.Serializer):
    """
    Frontend se base64 image aur title lega,
    Drawing model mein save karega.
    """
    title       = serializers.CharField(max_length=200, default='Untitled Sketch')
    image_data  = serializers.CharField()   # base64 string
    stroke_color= serializers.CharField(max_length=20, default='#00f5c4')
