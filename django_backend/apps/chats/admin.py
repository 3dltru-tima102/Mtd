from django.contrib import admin

from .models import Chat, ChatParticipant, Message, MessageReaction

admin.site.register(Chat)
admin.site.register(ChatParticipant)
admin.site.register(Message)
admin.site.register(MessageReaction)
