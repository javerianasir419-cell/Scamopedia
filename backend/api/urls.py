# /backend/api/urls.py
from django.urls import path
from scams.views import (
    ScamListCreateView,
    ScamDetailView,
    CategoryListView,
    CategoryCreateView,
    CategoryDetailView,
    CommentListCreateView,
    ToggleLikeView,
)

urlpatterns = [
    # Scam endpoints
    path("scams/", ScamListCreateView.as_view(), name="scam_list_create"),
    path("scams/<int:pk>/", ScamDetailView.as_view(), name="scam_detail"),

    # Category endpoints
    path("categories/", CategoryListView.as_view(), name="category_list"),
    path("categories/create/", CategoryCreateView.as_view(), name="category_create"),
    path("categories/<int:pk>/", CategoryDetailView.as_view(), name="category_detail"),

    # Comment endpoints (list + create under a scam)
    path("scams/<int:scam_id>/comments/", CommentListCreateView.as_view(), name="comment_list_create"),

    # Like toggle endpoint
    path("scams/<int:scam_id>/like/", ToggleLikeView.as_view(), name="toggle_like"),
]