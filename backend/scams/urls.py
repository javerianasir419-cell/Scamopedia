# scams/urls.py
from django.urls import path
from .views import (
    ScamListCreateView,
    ScamDetailView,
    CategoryListView,
    CategoryCreateView,
    CategoryDetailView,
    CommentListCreateView,
    ToggleLikeView,
)

app_name = "scams"

urlpatterns = [
    # Scams
    path("", ScamListCreateView.as_view(), name="scams-list"),
    path("<int:pk>/", ScamDetailView.as_view(), name="scams-detail"),

    # Categories
    path("categories/", CategoryListView.as_view(), name="categories-list"),
    path("categories/new/", CategoryCreateView.as_view(), name="categories-create"),
    path("categories/<int:pk>/", CategoryDetailView.as_view(), name="categories-detail"),

    # Comments under a scam
    path("<int:scam_id>/comments/", CommentListCreateView.as_view(), name="scams-comments"),

    # Like toggle
    path("<int:scam_id>/like/", ToggleLikeView.as_view(), name="scams-like"),
]