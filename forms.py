from django import forms
from django.forms.models import ModelForm

from .models import Services

class ServicesForm(ModelForm):
    class Meta:
        model = Services
        fields = ('name', 'day_and_data', 'time', 'procedure', 'phone')