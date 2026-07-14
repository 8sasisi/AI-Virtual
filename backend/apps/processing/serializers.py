from rest_framework import serializers

from .models import GenerationTask


class GenerationTaskSerializer(serializers.ModelSerializer):
    model_image_id = serializers.IntegerField(write_only=True, required=False)
    clothing_image_id = serializers.IntegerField(write_only=True, required=False)

    class Meta:
        model = GenerationTask
        fields = (
            "id",
            "model_image",
            "model_image_id",
            "clothing_image",
            "clothing_image_id",
            "color_hex",
            "color_name",
            "result_image",
            "status",
            "progress",
            "error_message",
            "created_at",
            "updated_at",
        )
        read_only_fields = (
            "id",
            "result_image",
            "status",
            "progress",
            "error_message",
            "created_at",
            "updated_at",
        )


class GenerationTaskStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = GenerationTask
        fields = ("id", "status", "progress", "result_image", "error_message")
