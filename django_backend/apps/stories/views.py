from django.shortcuts import get_object_or_404
from django.utils import timezone
from rest_framework import generics
from rest_framework.response import Response

from .models import Story, StoryComment, StoryLike, StoryView
from .serializers import StoryCommentSerializer, StorySerializer


class StoryListCreateView(generics.ListCreateAPIView):
    serializer_class = StorySerializer

    def get_queryset(self):
        return Story.objects.filter(expires_at__gt=timezone.now()).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class StoryRetrieveView(generics.RetrieveAPIView):
    serializer_class = StorySerializer
    queryset = Story.objects.all()

    def retrieve(self, request, *args, **kwargs):
        story = self.get_object()
        StoryView.objects.get_or_create(story=story, user=request.user)
        return super().retrieve(request, *args, **kwargs)


class StoryLikeToggleView(generics.GenericAPIView):
    def post(self, request, story_id):
        story = get_object_or_404(Story, id=story_id)
        like, created = StoryLike.objects.get_or_create(story=story, user=request.user)
        if not created:
            like.delete()
            return Response({'liked': False})
        return Response({'liked': True})


class StoryCommentCreateView(generics.CreateAPIView):
    serializer_class = StoryCommentSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
