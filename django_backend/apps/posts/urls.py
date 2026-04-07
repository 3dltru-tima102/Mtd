from django.urls import path

from .views import PostCommentCreateView, PostDetailView, PostListCreateView, ToggleLikeView, ToggleSaveView

urlpatterns = [
    path('', PostListCreateView.as_view()),
    path('<int:pk>/', PostDetailView.as_view()),
    path('<int:post_id>/like/', ToggleLikeView.as_view()),
    path('<int:post_id>/save/', ToggleSaveView.as_view()),
    path('comments/', PostCommentCreateView.as_view()),
]
