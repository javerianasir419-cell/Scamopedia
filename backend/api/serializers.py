# api/serializers.py
from rest_framework import serializers
from scams.models import Scam, ScamCategory, Comment
from users.models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]


class ScamCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ScamCategory
        fields = ["id", "name"]


class CommentSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ["id", "user", "content", "created_at", "parent_comment"]
        read_only_fields = ["user", "created_at"]


class ScamSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    categories = ScamCategorySerializer(many=True, read_only=True)
    category_ids = serializers.PrimaryKeyRelatedField(
        queryset=ScamCategory.objects.all(),
        many=True,
        write_only=True,
        source="categories"
    )
    comments = CommentSerializer(many=True, read_only=True)
    likes_count = serializers.SerializerMethodField()

    class Meta:
        model = Scam
        fields = [
            "id",
            "title",
            "description",
            "scam_date",
            "location",
            "user",
            "categories",
            "category_ids",
            "created_at",
            "likes_count",
            "comments",
        ]
        read_only_fields = ["user", "created_at", "likes_count", "comments"]

    def get_likes_count(self, obj):
        return obj.likes.count()