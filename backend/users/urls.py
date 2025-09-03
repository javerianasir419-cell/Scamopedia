# users/urls.py

from django.urls import path
from .views import UserListView, UserDetailView, RegisterUserView

urlpatterns = [
    path("", UserListView.as_view(), name="users_list"),
    path("<int:pk>/", UserDetailView.as_view(), name="users_detail"),
    path("register/", RegisterUserView.as_view(), name="users_register"),
]