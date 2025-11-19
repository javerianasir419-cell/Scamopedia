from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class UserSerializer(serializers.ModelSerializer):
    """Serializer for returning basic user details."""
    class Meta:
        model = User
        fields = ["id", "username", "email", "date_joined"]

class RegisterSerializer(serializers.ModelSerializer):
    """Serializer for handling user registration."""
    password = serializers.CharField(write_only=True, min_length=8)
    # We remove validators here to handle checks manually in validate()
    email = serializers.EmailField(required=True)
    username = serializers.CharField(required=True)

    class Meta:
        model = User
        fields = ["id", "username", "email", "password"]

    def validate(self, data):
        """
        Manually check for duplicates. This ensures we return a clean 
        400 Bad Request error instead of crashing the server.
        """
        # Check for duplicate username
        if User.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError({
                "username": ["A user with that username already exists."]
            })
        
        # Check for duplicate email
        if User.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError({
                "email": ["A user with that email already exists."]
            })
            
        return data

    def create(self, validated_data):
        """Create a new user safely using the standard create_user method."""
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )
        return user