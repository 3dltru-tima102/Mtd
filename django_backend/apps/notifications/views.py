from rest_framework import generics

from .models import DeviceToken, Notification
from .serializers import DeviceTokenSerializer, NotificationSerializer


class NotificationListView(generics.ListAPIView):
    serializer_class = NotificationSerializer

    def get_queryset(self):
        return Notification.objects.filter(recipient=self.request.user)


class DeviceTokenCreateView(generics.CreateAPIView):
    serializer_class = DeviceTokenSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
