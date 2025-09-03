# scams/serializers.py
from rest_framework import serializers
from .models import Scam, ScamCategory, Comment, Like


# --- Categories ---------------------------------------------------------------

class ScamCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ScamCategory
        fields = ["id", "name"]


# --- Comments -----------------------------------------------------------------

class CommentSerializer(serializers.ModelSerializer):
    # Read-only convenience for UI
    user_name = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Comment
        fields = [
            "id",
            "user",           # kept for completeness (read-only)
            "user_name",      # read-only
            "scam",
            "content",
            "parent_comment",
            "created_at",
        ]
        read_only_fields = ["user", "created_at"]

    def validate(self, attrs):
        """
        Ensure parent_comment (if provided) belongs to the same scam.
        """
        parent = attrs.get("parent_comment")
        scam = attrs.get("scam") or getattr(self.instance, "scam", None)
        if parent and scam and parent.scam_id != scam.id:
            raise serializers.ValidationError(
                {"parent_comment": "Parent comment must reference the same scam."}
            )
        return attrs

    def create(self, validated_data):
        """
        Attach the authenticated user automatically (if available).
        """
        request = self.context.get("request")
        if request and request.user and request.user.is_authenticated:
            validated_data["user"] = request.user
        return super().create(validated_data)


# --- Scams --------------------------------------------------------------------

class ScamSerializer(serializers.ModelSerializer):
    # Read-only convenience for UI
    user_name = serializers.CharField(source="user.username", read_only=True)

    # Read: nested categories
    categories = ScamCategorySerializer(many=True, read_only=True)

    # Write: category IDs -> categories M2M
    category_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        write_only=True,
        queryset=ScamCategory.objects.all(),
        source="categories",   # maps onto the M2M field
        help_text="List of category IDs."
    )

    # Read-only extras
    comments = CommentSerializer(many=True, read_only=True)
    likes_count = serializers.IntegerField(source="likes.count", read_only=True)

    class Meta:
        model = Scam
        fields = [
            "id",
            "user",           # kept (read-only)
            "user_name",
            "title",
            "description",
            "scam_date",
            "location",
            "created_at",
            "categories",     # read-only detailed categories
            "category_ids",   # write-only list of IDs
            "comments",
            "likes_count",
        ]
        read_only_fields = ["user", "created_at", "comments", "likes_count"]

    def create(self, validated_data):
        """
        Support write via `category_ids` (as `categories` in validated_data)
        and auto-attach request.user when authenticated.
        """
        # Pull categories passed via category_ids (source="categories")
        categories = validated_data.pop("categories", [])
        request = self.context.get("request")
        if request and request.user and request.user.is_authenticated:
            validated_data["user"] = request.user

        scam = Scam.objects.create(**validated_data)
        if categories:
            scam.categories.set(categories)
        return scam

    def update(self, instance, validated_data):
        """
        Allow updating scalar fields and categories in one go.
        """
        categories = validated_data.pop("categories", None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        if categories is not None:
            instance.categories.set(categories)
        return instance


# --- Optional: Like serializer (handy if you later expose likes) --------------

class LikeSerializer(serializers.ModelSerializer):
    user_name = serializers.CharField(source="user.username", read_only=True)

    class Meta:
        model = Like
        fields = ["id", "user", "user_name", "scam", "created_at"]
        read_only_fields = ["user", "created_at"]