# scams/models.py
from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _


class ScamCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)

    class Meta:
        ordering = ("name",)
        verbose_name = _("Scam category")
        verbose_name_plural = _("Scam categories")

    def __str__(self) -> str:
        return self.name


class Scam(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="scams",
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    scam_date = models.DateField(null=True, blank=True)
    location = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    # Through table keeps your explicit association model.
    categories = models.ManyToManyField(
        ScamCategory,
        through="ScamCategoryAssociation",
        related_name="scams",
    )

    class Meta:
        ordering = ("-created_at",)

    def __str__(self) -> str:
        return self.title


class ScamCategoryAssociation(models.Model):
    scam = models.ForeignKey(Scam, on_delete=models.CASCADE)
    category = models.ForeignKey(ScamCategory, on_delete=models.CASCADE)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("scam", "category"),
                name="uniq_scam_category",
            )
        ]

    def __str__(self) -> str:
        return f"{self.scam!s} ↔ {self.category!s}"


class Comment(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    scam = models.ForeignKey(
        Scam,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    content = models.TextField()
    parent_comment = models.ForeignKey(
        "self",
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name="replies",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self) -> str:
        uname = getattr(self.user, "username", "unknown")
        return f"Comment by {uname} on {self.scam!s}"


class Like(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="likes",
    )
    scam = models.ForeignKey(
        Scam,
        on_delete=models.CASCADE,
        related_name="likes",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=("user", "scam"),
                name="uniq_user_scam_like",
            )
        ]
        ordering = ("-created_at",)

    def __str__(self) -> str:
        uname = getattr(self.user, "username", "unknown")
        return f"Like({uname} → {self.scam!s})"