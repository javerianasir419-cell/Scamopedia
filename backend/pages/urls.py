# pages/urls.py
from django.urls import path
from .views import (
    home,
    # Users
    users_page, user_edit, user_delete,
    # Categories
    categories_page, delete_category,
    # Scams
    scams_page, scam_create, scam_edit, scam_delete,
)

urlpatterns = [
    # Home
    path("", home, name="home"),

    # Users
    path("users/", users_page, name="users_page"),
    path("users/<int:user_id>/edit/", user_edit, name="user_edit"),     # matches view: user_edit(request, user_id)
    path("users/<int:user_id>/delete/", user_delete, name="user_delete"),

    # Categories
    path("categories/", categories_page, name="categories_page"),
    path("categories/<int:pk>/delete/", delete_category, name="delete_category"),  # matches view: delete_category(request, pk)

    # Scams
    path("scams/", scams_page, name="scams_page"),
    path("scams/new/", scam_create, name="scam_create"),
    path("scams/<int:pk>/edit/", scam_edit, name="scam_edit"),          # matches view: scam_edit(request, pk)
    path("scams/<int:pk>/delete/", scam_delete, name="scam_delete"),
]