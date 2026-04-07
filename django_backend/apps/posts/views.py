from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.response import Response

from .models import Post, PostComment, PostLike, PostSave, PostView
from .serializers import PostCommentSerializer, PostSerializer


class PostListCreateView(generics.ListCreateAPIView):
    queryset = Post.objects.prefetch_related('media', 'likes', 'comments').all()
    serializer_class = PostSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class PostDetailView(generics.RetrieveAPIView):
    queryset = Post.objects.prefetch_related('media').all()
    serializer_class = PostSerializer

    def retrieve(self, request, *args, **kwargs):
        post = self.get_object()
        if request.user.is_authenticated:
            PostView.objects.get_or_create(post=post, user=request.user)
        return super().retrieve(request, *args, **kwargs)


class ToggleLikeView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, post_id):
        post = get_object_or_404(Post, id=post_id)
        like, created = PostLike.objects.get_or_create(post=post, user=request.user)
        if not created:
            like.delete()
            return Response({'liked': False})
        return Response({'liked': True}, status=status.HTTP_201_CREATED)


class ToggleSaveView(generics.GenericAPIView):
    def post(self, request, post_id):
        post = get_object_or_404(Post, id=post_id)
        saved, created = PostSave.objects.get_or_create(post=post, user=request.user)
        if not created:
            saved.delete()
            return Response({'saved': False})
        return Response({'saved': True}, status=status.HTTP_201_CREATED)


class PostCommentCreateView(generics.CreateAPIView):
    serializer_class = PostCommentSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
