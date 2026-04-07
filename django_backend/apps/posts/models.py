from django.conf import settings
from django.db import models

from apps.core.models import TimestampedModel


class Post(TimestampedModel):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='posts')
    caption = models.TextField(blank=True)
    tagged_users = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name='tagged_posts')

    class Meta:
        ordering = ['-created_at']


class PostMedia(TimestampedModel):
    IMAGE = 'image'
    VIDEO = 'video'
    TYPES = ((IMAGE, 'Image'), (VIDEO, 'Video'))
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='media')
    file = models.FileField(upload_to='posts/')
    media_type = models.CharField(max_length=10, choices=TYPES)
    order = models.PositiveSmallIntegerField(default=0)


class PostLike(TimestampedModel):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='likes')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('post', 'user')


class PostComment(TimestampedModel):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    parent = models.ForeignKey('self', on_delete=models.CASCADE, blank=True, null=True, related_name='replies')
    text = models.TextField()


class PostSave(TimestampedModel):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='saves')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('post', 'user')


class PostView(TimestampedModel):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='views')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('post', 'user')
