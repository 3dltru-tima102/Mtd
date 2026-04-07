from django.urls import path

from .views import DeviceTokenCreateView, NotificationListView

urlpatterns = [
    path('', NotificationListView.as_view()),
    path('devices/', DeviceTokenCreateView.as_view()),
]
