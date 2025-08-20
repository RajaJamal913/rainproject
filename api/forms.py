# predictions/forms.py
from django import forms
from .models import UserPrediction

class PredictionForm(forms.ModelForm):
    class Meta:
        model = UserPrediction
        fields = ["latitude", "longitude", "date"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"})
        }
