from django.shortcuts import get_object_or_404
from rest_framework import generics
from rest_framework.response import Response

from .models import Chat, ChatParticipant, Message
from .serializers import ChatSerializer, MessageSerializer


class ChatListCreateView(generics.ListCreateAPIView):
    serializer_class = ChatSerializer

    def get_queryset(self):
        return Chat.objects.filter(participants__user=self.request.user).distinct()

    def perform_create(self, serializer):
        chat = serializer.save(created_by=self.request.user)
        ChatParticipant.objects.create(chat=chat, user=self.request.user, is_admin=True)


class MessageListCreateView(generics.ListCreateAPIView):
    serializer_class = MessageSerializer

    def get_queryset(self):
        return Message.objects.filter(chat_id=self.kwargs['chat_id']).order_by('-created_at')

    def perform_create(self, serializer):
        serializer.save(sender=self.request.user, chat_id=self.kwargs['chat_id'])


class MessageDeleteForAllView(generics.GenericAPIView):
    def post(self, request, message_id):
        message = get_object_or_404(Message, id=message_id, sender=request.user)
        message.is_deleted = True
        message.text = 'Message deleted'
        message.media = None
        message.save(update_fields=['is_deleted', 'text', 'media'])
        return Response({'deleted': True})
