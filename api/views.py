from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import permissions, status
from .serializers import PredictionRequestSerializer
from .models import PredictionRequest
from django.contrib.auth.models import User
import requests
from django.shortcuts import get_object_or_404
from django.views.generic import ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .serializers import PredictionRequestSerializer

class RainPredictView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request):
        """
        Expected JSON:
        {
          "lat": 51.5074,
          "lon": -0.1278,
          "date": "2025-08-20"   # optional; if not provided, we'll use hourly forecast now
        }
        """
        data = request.data
        lat = data.get("lat")
        lon = data.get("lon")
        date = data.get("date")

        if lat is None or lon is None:
            return Response({"detail": "lat and lon required"}, status=status.HTTP_400_BAD_REQUEST)

        # Call Open-Meteo API (hourly precipitation)
        # For docs see open-meteo.com (no API key)
        params = {
            "latitude": lat,
            "longitude": lon,
            "hourly": "precipitation",
            "timezone": "UTC",
        }
        if date:
            # request daily summary for that date's hourly window (example)
            pass

        r = requests.get("https://api.open-meteo.com/v1/forecast", params=params)
        if r.status_code != 200:
            return Response({"detail": "external API error"}, status=status.HTTP_502_BAD_GATEWAY)

        forecast = r.json()

        # Very simple prediction: check if any hourly precipitation > 0.1 mm in next 24h
        hourly = forecast.get("hourly", {})
        precipitation = hourly.get("precipitation", [])
        will_rain = any(p > 0.1 for p in precipitation)

        result = {
            "will_rain": will_rain,
            "summary": "Rain expected" if will_rain else "No rain expected",
            "raw_forecast": forecast
        }

        # record in DB
        pr = PredictionRequest.objects.create(
            user=request.user,
            lat=lat,
            lon=lon,
            date=date,
            raw_input=data,
            prediction_result=result
        )

        serializer = PredictionRequestSerializer(pr)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
# api/views.py (or a new views.py)
from django.views.generic import TemplateView
from django.contrib.auth.mixins import LoginRequiredMixin

class PredictionPageView(LoginRequiredMixin, TemplateView):
    template_name = "prediction_form.html"

class PredictionHistoryView(LoginRequiredMixin, ListView):
    model = PredictionRequest
    template_name = "history.html"
    context_object_name = "predictions"
    paginate_by = 25  # optional

    def get_queryset(self):
        # return only this user's predictions
        return PredictionRequest.objects.filter(user=self.request.user).order_by("-requested_at")
        
class PredictionHistoryAPIList(generics.ListAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = PredictionRequestSerializer

    def get_queryset(self):
        return PredictionRequest.objects.filter(user=self.request.user).order_by("-requested_at")
