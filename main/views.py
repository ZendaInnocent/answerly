from django.shortcuts import render

from .models import Question


def question_list(request):
    questions = Question.objects.all()

    template_name = 'main/question_list.html'
    context = {
        'questions': questions,
    }

    return render(request, template_name, context)
