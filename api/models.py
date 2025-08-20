from django.db import models
from django.contrib.auth.models import User

class PredictionRequest(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="predictions")
    requested_at = models.DateTimeField(auto_now_add=True)
    lat = models.FloatField()
    lon = models.FloatField()
    date = models.DateField(null=True, blank=True)
    raw_input = models.JSONField(null=True, blank=True)
    prediction_result = models.JSONField(null=True, blank=True)

    def __str__(self):
        return f"{self.user.username} - {self.requested_at.isoformat()}"
