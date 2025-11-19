# config/urls.py

from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    # Admin panel
    path("admin/", admin.site.urls),

    # API endpoints
    path("api/users/", include("users.urls")),
    path("api/scams/", include("scams.urls")),
    path("api/", include("api.urls")),

    # JWT authentication endpoints
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # Frontend pages (temporary — will be replaced by React later)
    path("", include("pages.urls")),
]
