from django import forms
from .models import Doctor, Appointment
from datetime import date

class DoctorAvailabilityForm(forms.Form):
    date = forms.DateField(widget=forms.DateInput(attrs={'type': 'date'}))
    start_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))
    end_time = forms.TimeField(widget=forms.TimeInput(attrs={'type': 'time'}))
    interval = forms.IntegerField(min_value=15, max_value=60, initial=30)

class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['notes']
        widgets = {
            'date': forms.HiddenInput(),
            'time': forms.HiddenInput()
        }

class DoctorAvailabilityForm(forms.Form):
    date = forms.DateField(widget=forms.DateInput(attrs={'class': 'form-control'}))
    start_time = forms.TimeField(widget=forms.TimeInput(attrs={'class': 'form-control'}))
    end_time = forms.TimeField(widget=forms.TimeInput(attrs={'class': 'form-control'}))
    interval = forms.IntegerField(
        min_value=15,
        max_value=60,
        initial=30,
        widget=forms.NumberInput(attrs={'class': 'form-control'}))