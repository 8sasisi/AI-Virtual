from rest_framework import serializers

from .models import GenerationHistory


class GenerationHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = GenerationHistory
        fields = "__all__"
        read_only_fields = ("id", "created_at")
