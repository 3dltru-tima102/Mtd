from django.urls import path

from .views import FollowToggleView, MeView

urlpatterns = [
    path('me/', MeView.as_view()),
    path('<int:user_id>/follow/', FollowToggleView.as_view()),
]
