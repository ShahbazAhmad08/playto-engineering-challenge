from rest_framework import serializers
from django.contrib.auth.models import User
from .models import Comment


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]



class PostFeedSerializer(serializers.ModelSerializer):
    author = UserSerializer()
    like_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Post
        fields = [
            "id",
            "author",
            "content",
            "created_at",
            "like_count",
        ]

class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer()
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = [
            "id",
            "author",
            "content",
            "created_at",
            "replies",
        ]

    def get_replies(self, obj):
        # replies are injected dynamically (see tree builder)
        return obj.replies_tree
