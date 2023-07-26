from django import forms
from django.contrib.auth import get_user_model

from .models import Answer, Question


class QuestionForm(forms.ModelForm):
    user = forms.ModelChoiceField(
        widget=forms.HiddenInput,
        queryset=get_user_model().objects.all(),
        disabled=True,
    )

    class Meta:
        model = Question
        fields = [
            'title',
            'text',
            'user',
            'tags',
        ]


class AnswerForm(forms.ModelForm):
    user = forms.ModelChoiceField(
        widget=forms.HiddenInput,
        queryset=get_user_model().objects.all(),
        disabled=True,
    )
    question = forms.ModelChoiceField(
        widget=forms.HiddenInput,
        queryset=Question.objects.all(),
        disabled=True,
    )

    class Meta:
        model = Answer
        fields = [
            'text',
            'user',
            'question',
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
