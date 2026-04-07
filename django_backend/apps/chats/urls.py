from django.urls import path

from .views import ChatListCreateView, MessageDeleteForAllView, MessageListCreateView

urlpatterns = [
    path('', ChatListCreateView.as_view()),
    path('<int:chat_id>/messages/', MessageListCreateView.as_view()),
    path('messages/<int:message_id>/delete-for-all/', MessageDeleteForAllView.as_view()),
]
