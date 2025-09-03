# scams/admin.py
from django.contrib import admin
from .models import Scam, ScamCategory, ScamCategoryAssociation, Comment, Like


@admin.register(Scam)
class ScamAdmin(admin.ModelAdmin):
    list_display = ("title", "user", "created_at", "location")
    search_fields = ("title", "description", "location")
    list_filter = ("created_at", "categories")


@admin.register(ScamCategory)
class ScamCategoryAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)


@admin.register(ScamCategoryAssociation)
class ScamCategoryAssociationAdmin(admin.ModelAdmin):
    list_display = ("scam", "category")
    search_fields = ("scam__title", "category__name")


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("scam", "user", "created_at")
    search_fields = ("scam__title", "user__username", "content")
    list_filter = ("created_at",)


@admin.register(Like)
class LikeAdmin(admin.ModelAdmin):
    list_display = ("scam", "user", "created_at")
    search_fields = ("scam__title", "user__username")