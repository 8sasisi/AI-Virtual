from django.conf import settings
from django.db import models


class GenerationHistory(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, null=True, blank=True, db_index=True
    )
    model_image = models.ImageField(upload_to="history/models/")
    clothing_image = models.ImageField(upload_to="history/clothing/")
    result_image = models.ImageField(upload_to="history/results/")
    color_hex = models.CharField(max_length=7, blank=True, default="")
    color_name = models.CharField(max_length=100, blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        verbose_name_plural = "generation histories"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["user", "-created_at"]),
        ]

    def __str__(self):
        return f"History {self.id} - {self.created_at}"
