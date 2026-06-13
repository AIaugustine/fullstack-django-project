# properties/models.py
from django.conf import settings
from django.db import models
from agents.models import Agent


class Property(models.Model):
    title = models.CharField(max_length=300)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to="properties/", blank=True, null=True)
    address = models.CharField(max_length=255, blank=True)
    owner = models.ForeignKey(
        Agent,
        on_delete=models.CASCADE,
        related_name="properties",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class PropertyReview(models.Model):
    RATING_CHOICES = [(i, str(i)) for i in range(1, 6)]

    property = models.ForeignKey(
        Property,
        on_delete=models.CASCADE,
        related_name="reviews",
    )
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="property_reviews",
    )
    rating = models.PositiveSmallIntegerField(choices=RATING_CHOICES, default=5)
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-created_at"]
        constraints = [
            models.UniqueConstraint(
                fields=["property", "user"],
                name="unique_review_per_user_per_property",
            )
        ]

    def __str__(self):
        return f"{self.user.username} - {self.property.title} ({self.rating})"