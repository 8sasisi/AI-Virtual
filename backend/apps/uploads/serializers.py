from rest_framework import serializers

from .models import ClothingImage, ModelImage


class ModelImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ModelImage
        fields = ("id", "image", "uploaded_at")
        read_only_fields = ("id", "uploaded_at")


class ClothingImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ClothingImage
        fields = ("id", "image", "uploaded_at")
        read_only_fields = ("id", "uploaded_at")
