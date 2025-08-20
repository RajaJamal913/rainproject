from rest_framework import serializers
from .models import PredictionRequest

class PredictionRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = PredictionRequest
        fields = ["id", "user", "requested_at", "lat", "lon", "date", "raw_input", "prediction_result"]
        read_only_fields = ["id", "requested_at", "prediction_result"]
