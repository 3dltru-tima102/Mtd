from rest_framework import serializers

from .models import Story, StoryComment


class StorySerializer(serializers.ModelSerializer):
    views_count = serializers.IntegerField(source='views.count', read_only=True)

    class Meta:
        model = Story
        fields = ['id', 'user', 'file', 'media_type', 'text', 'expires_at', 'views_count', 'created_at']
        read_only_fields = ['user']


class StoryCommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = StoryComment
        fields = ['id', 'story', 'user', 'text', 'created_at']
        read_only_fields = ['user']
