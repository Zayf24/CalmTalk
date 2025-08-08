from django import forms
from .models import JournalEntry, Mood

class JournalEntryForm(forms.ModelForm):
    mood = forms.ModelChoiceField(queryset=Mood.objects.all(), widget=forms.RadioSelect)

    class Meta:
        model = JournalEntry
        fields = ['mood', 'content']

