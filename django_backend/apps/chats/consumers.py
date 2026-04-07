import json

from channels.db import database_sync_to_async
from channels.generic.websocket import AsyncWebsocketConsumer

from .models import Message


class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.chat_id = self.scope['url_route']['kwargs']['chat_id']
        self.room_group_name = f'chat_{self.chat_id}'
        await self.channel_layer.group_add(self.room_group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.room_group_name, self.channel_name)

    async def receive(self, text_data):
        data = json.loads(text_data)
        user = self.scope['user']
        text = data.get('text', '')
        message_id = await self.save_message(user.id, self.chat_id, text)

        await self.channel_layer.group_send(
            self.room_group_name,
            {'type': 'chat_message', 'message': {'id': message_id, 'sender_id': user.id, 'text': text}},
        )

    async def chat_message(self, event):
        await self.send(text_data=json.dumps(event['message']))

    @database_sync_to_async
    def save_message(self, user_id, chat_id, text):
        message = Message.objects.create(sender_id=user_id, chat_id=chat_id, text=text)
        return message.id
