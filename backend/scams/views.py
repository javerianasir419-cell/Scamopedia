# scams/views.py
from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Scam, ScamCategory, Comment, Like
from .serializers import (
    ScamSerializer,
    ScamCategorySerializer,
    CommentSerializer,
)


# --- Scams ---
class ScamListCreateView(generics.ListCreateAPIView):
    """
    List all scams (newest first) and create a new scam.
    """
    queryset = (
        Scam.objects
        .select_related("user")
        .prefetch_related("categories", "comments", "likes")
        .order_by("-created_at")
    )
    serializer_class = ScamSerializer
    permission_classes = [permissions.AllowAny]  # tighten later

    def perform_create(self, serializer):
        # TEMP: attach request.user if logged in, otherwise None.
        # Replace with: serializer.save(user=self.request.user) after adding auth.
        first_user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(user=first_user)


class ScamDetailView(generics.RetrieveAPIView):
    """
    Retrieve a single scam.
    """
    queryset = (
        Scam.objects
        .select_related("user")
        .prefetch_related("categories", "comments", "likes")
    )
    serializer_class = ScamSerializer
    permission_classes = [permissions.AllowAny]


# --- Categories ---
class CategoryListView(generics.ListAPIView):
    """
    List all scam categories (alphabetical).
    """
    queryset = ScamCategory.objects.all().order_by("name")
    serializer_class = ScamCategorySerializer
    permission_classes = [permissions.AllowAny]


class CategoryCreateView(generics.CreateAPIView):
    """
    Create a new scam category.
    """
    queryset = ScamCategory.objects.all()
    serializer_class = ScamCategorySerializer
    permission_classes = [permissions.AllowAny]


class CategoryDetailView(generics.RetrieveAPIView):
    """
    Retrieve a single scam category by ID.
    """
    queryset = ScamCategory.objects.all()
    serializer_class = ScamCategorySerializer
    permission_classes = [permissions.AllowAny]


# --- Comments (list + create under a scam) ---
class CommentListCreateView(generics.ListCreateAPIView):
    """
    For a given scam (scam_id URL kwarg):
      - GET: list comments (newest first)
      - POST: create a comment for that scam
    """
    serializer_class = CommentSerializer
    permission_classes = [permissions.AllowAny]  # tighten later

    def get_queryset(self):
        return (
            Comment.objects
            .filter(scam_id=self.kwargs["scam_id"])
            .select_related("user", "scam")
            .order_by("-created_at")
        )

    def perform_create(self, serializer):
        scam = get_object_or_404(Scam, pk=self.kwargs["scam_id"])
        user = self.request.user if self.request.user.is_authenticated else None
        serializer.save(scam=scam, user=user)


# --- Like toggle ---
class ToggleLikeView(APIView):
    """
    Toggle like for a scam. Requires authentication (currently relaxed).
    """
    permission_classes = [permissions.AllowAny]  # tighten later

    def post(self, request, scam_id):
        scam = get_object_or_404(Scam, pk=scam_id)
        user = request.user if request.user.is_authenticated else None

        if not user:
            # Like model requires a user; return 401 for now.
            return Response(
                {"detail": "Login required to like."},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        like, created = Like.objects.get_or_create(user=user, scam=scam)
        if not created:
            like.delete()
            liked = False
        else:
            liked = True

        return Response({"liked": liked, "likes_count": scam.likes.count()})