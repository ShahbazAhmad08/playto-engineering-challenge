from django.contrib.contenttypes.models import ContentType
from django.db import transaction, IntegrityError
from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status

from .models import Post, Comment, Like, KarmaTransaction


@api_view(["POST"])
@permission_classes([IsAuthenticated])
def like_object(request):
    """
    Like a Post or Comment safely (no double-like, concurrency-safe)
    """
    user = request.user
    object_type = request.data.get("type")  # "post" or "comment"
    object_id = request.data.get("id")

    if object_type not in ["post", "comment"]:
        return Response({"error": "Invalid type"}, status=400)

    model = Post if object_type == "post" else Comment
    obj = get_object_or_404(model, id=object_id)

    content_type = ContentType.objects.get_for_model(model)

    try:
        with transaction.atomic():
            like = Like.objects.create(
                user=user,
                content_type=content_type,
                object_id=obj.id,
            )

            # Karma rules
            points = 5 if object_type == "post" else 1
            reason = (
                KarmaTransaction.POST_LIKE
                if object_type == "post"
                else KarmaTransaction.COMMENT_LIKE
            )

            KarmaTransaction.objects.create(
                user=obj.author,
                points=points,
                reason=reason,
            )

    except IntegrityError:
        # UniqueConstraint hit → already liked
        return Response(
            {"message": "Already liked"},
            status=status.HTTP_200_OK
        )

    return Response(
        {"message": "Liked successfully"},
        status=status.HTTP_201_CREATED
    )
