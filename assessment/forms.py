from django import forms
from .models import Question

class AssessmentForm(forms.Form):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        questions = Question.objects.all()
        for question in questions:
            self.fields[f'question_{question.id}'] = forms.ChoiceField(
                choices=question.choice_set.values_list('id', 'text'),
                widget=forms.RadioSelect,
                label=question.text,
                
            )