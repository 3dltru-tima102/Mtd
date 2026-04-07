from django.contrib import admin

from .models import Story, StoryComment, StoryLike, StoryView

admin.site.register(Story)
admin.site.register(StoryView)
admin.site.register(StoryLike)
admin.site.register(StoryComment)
