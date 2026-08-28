from django import forms

from .models import Answer, Question


class QuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = [
            'title',
            'text',
            'tags',
        ]


class AnswerForm(forms.ModelForm):
    class Meta:
        model = Answer
        fields = [
            'text',
        ]
        labels = {
            'text': '',
        }
        widgets = {
            'text': forms.Textarea(
                attrs={
                    'rows': 4,
                }
            )
        }
