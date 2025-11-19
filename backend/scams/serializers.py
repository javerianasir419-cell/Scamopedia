from rest_framework import serializers
from django.contrib.auth import get_user_model

from .models import (
    ScamCategory,
    Scam,
    ScamCategoryAssociation,
    Comment,
    Like
)

User = get_user_model()


# -----------------------------
# Scam Category
# -----------------------------
class ScamCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ScamCategory
        fields = ["id", "name"]


# -----------------------------
# Comment (Nested Replies)
# -----------------------------
class CommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = [
            "id",
            "user",
            "content",
            "created_at",
            "parent_comment",
            "replies",
        ]

    def get_replies(self, obj):
        # Recursive serializer for nested replies
        replies = obj.replies.all()
        return CommentSerializer(replies, many=True).data


# -----------------------------
# Like
# -----------------------------
class LikeSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Like
        fields = ["id", "user", "created_at"]


# -----------------------------
# ScamCategoryAssociation (Optional)
# -----------------------------
class ScamCategoryAssociationSerializer(serializers.ModelSerializer):
    category = ScamCategorySerializer()

    class Meta:
        model = ScamCategoryAssociation
        fields = ["id", "category"]


# -----------------------------
# Scam
# -----------------------------
class ScamSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    categories = ScamCategorySerializer(many=True, read_only=True)
    category_ids = serializers.PrimaryKeyRelatedField(
        queryset=ScamCategory.objects.all(),
        many=True,
        write_only=True,
        required=False
    )

    comments = CommentSerializer(many=True, read_only=True)
    likes_count = serializers.SerializerMethodField()
    user_has_liked = serializers.SerializerMethodField()

    class Meta:
        model = Scam
        fields = [
            "id",
            "user",
            "title",
            "description",
            "scam_date",
            "location",
            "created_at",
            "categories",
            "category_ids",
            "comments",
            "likes_count",
            "user_has_liked",
        ]

    def get_likes_count(self, obj):
        return obj.likes.count()

    def get_user_has_liked(self, obj):
        request = self.context.get("request")
        if request and request.user.is_authenticated:
            return obj.likes.filter(user=request.user).exists()
        return False

    def create(self, validated_data):
        category_ids = validated_data.pop("category_ids", [])
        scam = Scam.objects.create(**validated_data)

        # Connect categories via the through table
        for cat in category_ids:
            ScamCategoryAssociation.objects.create(scam=scam, category=cat)

        return scam

    def update(self, instance, validated_data):
        category_ids = validated_data.pop("category_ids", None)

        # Update basic fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()

        # If categories provided, replace associations
        if category_ids is not None:
            ScamCategoryAssociation.objects.filter(scam=instance).delete()
            for cat in category_ids:
                ScamCategoryAssociation.objects.create(scam=instance, category=cat)

        return instance
