import uuid

from django.conf import settings
from django.db import models


def model_image_path(instance, filename):
    ext = filename.split(".")[-1]
    return f"uploads/models/{uuid.uuid4()}.{ext}"


def clothing_image_path(instance, filename):
    ext = filename.split(".")[-1]
    return f"uploads/clothing/{uuid.uuid4()}.{ext}"


class ModelImage(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, db_index=True
    )
    image = models.ImageField(upload_to=model_image_path)
    uploaded_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        indexes = [
            models.Index(fields=["user", "-uploaded_at"]),
        ]

    def __str__(self):
        return f"Model {self.id} - {self.uploaded_at}"


class ClothingImage(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, db_index=True
    )
    image = models.ImageField(upload_to=clothing_image_path)
    uploaded_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        indexes = [
            models.Index(fields=["user", "-uploaded_at"]),
        ]

    def __str__(self):
        return f"Clothing {self.id} - {self.uploaded_at}"
