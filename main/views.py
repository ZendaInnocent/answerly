from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import get_object_or_404, render
from django.views.generic import CreateView

from . import forms
from .models import Question


def question_list(request):
    questions = Question.objects.all()

    template_name = 'main/question_list.html'
    context = {
        'questions': questions,
    }

    return render(request, template_name, context)


def question_detail(request, slug):
    question = get_object_or_404(Question, slug=slug)

    template_name = 'main/question_detail.html'
    context = {
        'question': question,
    }

    return render(request, template_name, context)


class QuestionAskView(LoginRequiredMixin, CreateView):
    form_class = forms.QuestionForm
    template_name = 'main/ask_question.html'

    def get_initial(self):
        return {'user': self.request.user}
