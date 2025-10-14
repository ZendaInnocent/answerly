from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views.decorators.csrf import csrf_exempt
from django.views.generic import CreateView, ListView

from .forms import AnswerForm, QuestionForm
from .models import Answer, AnswerVote, Question


def index(request):
    context = {}
    return render(request, 'main/index.html', context)


class QuestionListView(ListView):
    model = Question
    context_object_name = 'questions'


def question_detail_view(request, slug):
    question = get_object_or_404(Question, slug=slug)
    answer_form = get_answer_form(question, request.user)
    paginator = Paginator(question.answers.all(), 10)
    page_number = request.GET.get('page', 1)
    answers = paginator.get_page(page_number)

    context = {
        'question': question,
        'answer_form': answer_form,
        'answers': answers,
    }
    return render(request, 'main/question_detail.html', context)


class QuestionAskView(LoginRequiredMixin, CreateView):
    form_class = QuestionForm
    template_name = 'main/ask_question.html'

    def get_initial(self):
        return {
            'user': self.request.user,
        }

    def get_success_url(self):
        return reverse('main:question-list')


def answer_create_update_view(request, slug):
    template_name = 'main/partials/answer.html'
    question = get_object_or_404(Question, slug=slug)

    if request.method == 'POST':
        answer = Answer.objects.create(
            question=question,
            user=request.user,
            text=request.POST.get('text'),
        )
        return render(
            request,
            template_name,
            {'answer': answer},
        )


def get_answer_form(question, user):
    if user == question.user:
        # user should not answer his/her own question
        return None
    else:
        return AnswerForm(
            initial={
                'question': question,
                'user': user,
            }
        )


def tag_detail_view(request, slug):
    tag = Question.tags.get(slug=slug)
    questions = Question.objects.filter(tags=tag)
    context = {'questions': questions, 'tag': tag}
    return render(request, 'main/question_list.html', context)


@csrf_exempt
@login_required
def answer_upvote_view(request, answer_id):
    answer = get_object_or_404(Answer, pk=answer_id)
    user = request.user

    AnswerVote.objects.create(
        answer=answer,
        user=user,
        vote_type='up',
    )
    return render(request, 'main/partials/answer.html', {'answer': answer})
