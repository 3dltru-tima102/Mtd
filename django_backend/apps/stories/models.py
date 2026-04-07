from datetime import timedelta

from django.conf import settings
from django.db import models
from django.utils import timezone

from apps.core.models import TimestampedModel


class Story(TimestampedModel):
    IMAGE = 'image'
    VIDEO = 'video'
    TYPES = ((IMAGE, 'Image'), (VIDEO, 'Video'))

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='stories')
    file = models.FileField(upload_to='stories/')
    media_type = models.CharField(max_length=10, choices=TYPES)
    text = models.CharField(max_length=120, blank=True)
    expires_at = models.DateTimeField(default=lambda: timezone.now() + timedelta(hours=24))

    @property
    def is_expired(self):
        return timezone.now() >= self.expires_at


class StoryView(TimestampedModel):
    story = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='views')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('story', 'user')


class StoryLike(TimestampedModel):
    story = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('story', 'user')


class StoryComment(TimestampedModel):
    story = models.ForeignKey(Story, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    text = models.TextField()
