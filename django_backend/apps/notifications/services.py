import os

import requests

from .models import DeviceToken, Notification


FCM_ENDPOINT = 'https://fcm.googleapis.com/fcm/send'


def create_notification(*, recipient, actor, verb, payload=None):
    notification = Notification.objects.create(
        recipient=recipient,
        actor=actor,
        verb=verb,
        payload=payload or {},
    )
    send_push_notification(recipient.id, {'title': f'New {verb}', 'body': str(payload or {})})
    return notification


def send_push_notification(user_id, data):
    server_key = os.getenv('FCM_SERVER_KEY')
    if not server_key:
        return
    tokens = list(DeviceToken.objects.filter(user_id=user_id).values_list('token', flat=True))
    if not tokens:
        return
    headers = {'Authorization': f'key={server_key}', 'Content-Type': 'application/json'}
    payload = {'registration_ids': tokens, 'notification': data}
    requests.post(FCM_ENDPOINT, json=payload, headers=headers, timeout=5)
