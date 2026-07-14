import uuid

from django.conf import settings
from django.db import models


def result_image_path(instance, filename):
    ext = filename.split(".")[-1]
    return f"results/{uuid.uuid4()}.{ext}"


class GenerationTask(models.Model):
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("processing", "Processing"),
        ("completed", "Completed"),
        ("failed", "Failed"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, db_index=True
    )
    model_image = models.ImageField(upload_to="temp/models/")
    clothing_image = models.ImageField(upload_to="temp/clothing/")
    color_hex = models.CharField(max_length=7, blank=True, default="")
    color_name = models.CharField(max_length=100, blank=True, default="")
    result_image = models.ImageField(upload_to=result_image_path, null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending", db_index=True)
    progress = models.IntegerField(default=0)
    error_message = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        indexes = [
            models.Index(fields=["status", "-created_at"]),
            models.Index(fields=["user", "-created_at"]),
        ]

    def __str__(self):
        return f"Generation {self.id} - {self.status}"
