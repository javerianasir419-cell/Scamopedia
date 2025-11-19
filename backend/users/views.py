# users/views.py

from rest_framework import generics, permissions
from .models import User
from .serializers import UserSerializer, RegisterSerializer


class UserListView(generics.ListAPIView):
    """
    List all users.
    """
    queryset = User.objects.all().order_by("id")
    serializer_class = UserSerializer
    # Only authenticated users should see the full user list
    permission_classes = [permissions.IsAuthenticated]


class UserDetailView(generics.RetrieveUpdateDestroyAPIView):
    """
    Retrieve, update or delete a single user by ID.
    """
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]


class RegisterUserView(generics.CreateAPIView):
    """
    Register a new user.
    """
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]
    authentication_classes = [] 
