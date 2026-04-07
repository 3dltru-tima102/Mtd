from rest_framework import serializers

from .models import Post, PostComment, PostLike, PostMedia, PostSave, PostView


class PostMediaSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostMedia
        fields = ['id', 'file', 'media_type', 'order']


class PostCommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = PostComment
        fields = ['id', 'post', 'user', 'parent', 'text', 'created_at']
        read_only_fields = ['user']


class PostSerializer(serializers.ModelSerializer):
    media = PostMediaSerializer(many=True, required=False)
    likes_count = serializers.IntegerField(source='likes.count', read_only=True)
    comments_count = serializers.IntegerField(source='comments.count', read_only=True)
    views_count = serializers.IntegerField(source='views.count', read_only=True)

    class Meta:
        model = Post
        fields = ['id', 'user', 'caption', 'tagged_users', 'media', 'likes_count', 'comments_count', 'views_count', 'created_at']
        read_only_fields = ['user']

    def create(self, validated_data):
        media_data = validated_data.pop('media', [])
        post = Post.objects.create(**validated_data)
        for item in media_data:
            PostMedia.objects.create(post=post, **item)
        return post


class SimpleToggleSerializer(serializers.Serializer):
    post_id = serializers.IntegerField()
