# /backend/scams/views.py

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
    # Only authenticated users can create scams
    permission_classes = [permissions.IsAuthenticatedOrReadOnly] 

    def perform_create(self, serializer):
                serializer.save(user=self.request.user)


class ScamDetailView(generics.RetrieveUpdateDestroyAPIView): 
    """
    Retrieve, update, or delete a single scam.
    """
    queryset = (
        Scam.objects
        .select_related("user")
        .prefetch_related("categories", "comments", "likes")
    )
    serializer_class = ScamSerializer
    # Only logged-in users can modify scams
    permission_classes = [permissions.IsAuthenticated] 


# --- Categories ---
class CategoryListView(generics.ListAPIView):
    """
    List all scam categories (alphabetical).
    """
    queryset = ScamCategory.objects.all().order_by("name")
    serializer_class = ScamCategorySerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]


class CategoryCreateView(generics.CreateAPIView):
    """
    Create a new scam category.
    """
    queryset = ScamCategory.objects.all()
    serializer_class = ScamCategorySerializer
    permission_classes = [permissions.IsAuthenticated]


class CategoryDetailView(generics.RetrieveUpdateDestroyAPIView): 
    """
    Retrieve, update, or delete a single scam category by ID.
    """
    queryset = ScamCategory.objects.all()
    serializer_class = ScamCategorySerializer
    permission_classes = [permissions.IsAuthenticated]


# --- Comments (list + create under a scam) ---
class CommentListCreateView(generics.ListCreateAPIView):
    """
    For a given scam (scam_id URL kwarg):
      - GET: list comments (newest first)
      - POST: create a comment for that scam
    """
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return (
            Comment.objects
            .filter(scam_id=self.kwargs["scam_id"])
            .select_related("user", "scam")
            .order_by("-created_at")
        )

    def perform_create(self, serializer):
        # Ensure comments are also linked to the user
        scam = get_object_or_404(Scam, pk=self.kwargs["scam_id"])
        serializer.save(scam=scam, user=self.request.user)


# --- Like toggle ---
class ToggleLikeView(APIView):
    """
    Toggle like for a scam. Requires authentication.
    """
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, scam_id):
        scam = get_object_or_404(Scam, pk=scam_id)
        user = request.user 

        like, created = Like.objects.get_or_create(user=user, scam=scam)
        if not created:
            like.delete()
            liked = False
        else:
            liked = True

        return Response({"liked": liked, "likes_count": scam.likes.count()})