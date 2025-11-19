# users/urls.py
from django.urls import path
from .views import (
    UserListView,
    UserDetailView,
    RegisterUserView,
)
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    # Core user routes
    path("", UserListView.as_view(), name="users_list"),
    path("<int:pk>/", UserDetailView.as_view(), name="users_detail"),
    path("register/", RegisterUserView.as_view(), name="users_register"),

    # Authentication (JWT) — for React frontend
    path("login/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
