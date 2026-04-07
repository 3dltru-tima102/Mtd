from django.urls import path

from .views import StoryCommentCreateView, StoryLikeToggleView, StoryListCreateView, StoryRetrieveView

urlpatterns = [
    path('', StoryListCreateView.as_view()),
    path('<int:pk>/', StoryRetrieveView.as_view()),
    path('<int:story_id>/like/', StoryLikeToggleView.as_view()),
    path('comments/', StoryCommentCreateView.as_view()),
]
