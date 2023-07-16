from django.shortcuts import get_object_or_404, render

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
