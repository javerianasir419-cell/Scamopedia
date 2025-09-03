# users/views.py

from rest_framework import generics, permissions
from .models import User
from .serializers import UserSerializer, RegisterSerializer


class UserListView(generics.ListAPIView):
    """
    API endpoint that allows all users to be listed.
    """
    queryset = User.objects.all().order_by("id")
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]


class UserDetailView(generics.RetrieveAPIView):
    """
    API endpoint that allows a single user to be retrieved by ID.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]


class RegisterUserView(generics.CreateAPIView):
    """
    API endpoint that allows new users to register.
    """
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    authentication_classes = []  # No CSRF/auth required for API clients