from django.urls import path
from .views import PredictionPageView, RainPredictView,PredictionHistoryView,PredictionHistoryAPIList

urlpatterns = [
    path("predict/", RainPredictView.as_view(), name="predict"),
     path("prediction/", PredictionPageView.as_view(), name="prediction_page"),
      path("predict/history/", PredictionHistoryView.as_view(), name="prediction_history"),          # server page
    path("api/predict/history/", PredictionHistoryAPIList.as_view(), name="api_prediction_history"), # API

]
