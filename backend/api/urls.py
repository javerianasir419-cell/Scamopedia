# api/urls.py
from django.urls import path
from scams.views import (
    ScamListCreateView,
    ScamDetailView,
    CategoryListView,
    CommentListCreateView,
    ToggleLikeView,
)

urlpatterns = [
    # Scam endpoints
    path("scams/", ScamListCreateView.as_view(), name="scam_list"),
    path("scams/<int:pk>/", ScamDetailView.as_view(), name="scam_detail"),

    # Category endpoints
    path("categories/", CategoryListView.as_view(), name="category_list"),

    # Comment endpoints (list + create under a scam)
    path("scams/<int:scam_id>/comments/", CommentListCreateView.as_view(), name="comment_list_create"),

    # Like toggle endpoint
    path("scams/<int:scam_id>/like/", ToggleLikeView.as_view(), name="toggle_like"),
]