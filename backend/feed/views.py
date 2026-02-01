from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from django.contrib.contenttypes.models import ContentType
from django.db.models import Count
from django.db import models

from .models import Post, Comment
from .serializers import CommentSerializer
from .utils import build_comment_tree

from datetime import timedelta
from django.utils.timezone import now
from django.db.models import Sum



from .models import KarmaTransaction

@api_view(["GET"])
def post_comments(request, post_id):
    post = get_object_or_404(Post, id=post_id)

    comments = (
        Comment.objects
        .filter(post=post)
        .select_related("author")
        .order_by("created_at")
    )

    tree = build_comment_tree(comments)
    serializer = CommentSerializer(tree, many=True)

    return Response(serializer.data)


@api_view(["GET"])
def leaderboard(request):
    last_24h = now() - timedelta(hours=24)

    data = (
        KarmaTransaction.objects
        .filter(created_at__gte=last_24h)
        .values("user__id", "user__username")
        .annotate(total_karma=Sum("points"))
        .order_by("-total_karma")[:5]
    )

    return Response(data)

@api_view(["GET"])
def post_feed(request):
    post_type = ContentType.objects.get_for_model(Post)

    posts = (
        Post.objects
        .select_related("author")
        .annotate(
            like_count=Count(
                "id",
                filter=models.Q(
                    like__content_type=post_type
                ),
                distinct=True
            )
        )
        .order_by("-created_at")
    )

    serializer = PostFeedSerializer(posts, many=True)
    return Response(serializer.data)