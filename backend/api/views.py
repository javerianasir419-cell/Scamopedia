# api/views.py
from django.shortcuts import get_object_or_404
from rest_framework import generics, permissions, status
from rest_framework.response import Response
from rest_framework.views import APIView

from scams.models import Scam, ScamCategory, Comment, Like
from .serializers import ScamSerializer, ScamCategorySerializer, CommentSerializer


# ----- Scam Views -----
class ScamListCreateView(generics.ListCreateAPIView):
    queryset = (
        Scam.objects
        .select_related("user")
        .prefetch_related("categories", "comments", "likes")
        .order_by("-created_at")
    )
    serializer_class = ScamSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # Requires authentication (per IsAuthenticatedOrReadOnly)
        serializer.save(user=self.request.user)


class ScamDetailView(generics.RetrieveAPIView):
    queryset = (
        Scam.objects
        .select_related("user")
        .prefetch_related("categories", "comments", "likes")
    )
    serializer_class = ScamSerializer
    permission_classes = [permissions.AllowAny]


# ----- Category Views -----
class CategoryListView(generics.ListAPIView):
    queryset = ScamCategory.objects.all().order_by("name")
    serializer_class = ScamCategorySerializer
    permission_classes = [permissions.AllowAny]


# ----- Comment Views -----
class CommentCreateView(generics.CreateAPIView):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        scam_id = self.request.data.get("scam_id")
        scam = get_object_or_404(Scam, id=scam_id)
        serializer.save(user=self.request.user, scam=scam)


# ----- Like Toggle -----
class LikeToggleView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, scam_id):
        scam = get_object_or_404(Scam, id=scam_id)
        user = request.user

        like, created = Like.objects.get_or_create(user=user, scam=scam)
        if not created:
            # Already liked -> unlike
            like.delete()
            return Response(
                {"liked": False, "likes_count": scam.likes.count()},
                status=status.HTTP_200_OK,
            )

        # Newly liked
        return Response(
            {"liked": True, "likes_count": scam.likes.count()},
            status=status.HTTP_200_OK,
        )