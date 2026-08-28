from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.paginator import Paginator
from django.db import IntegrityError
from django.shortcuts import get_object_or_404, render
from django.urls import reverse
from django.views.decorators.http import require_POST
from django.views.generic import CreateView, ListView

from .forms import AnswerForm, QuestionForm
from .models import Answer, AnswerVote, Question


class QuestionListView(ListView):
    model = Question
    context_object_name = 'questions'


def question_detail_view(request, slug):
    question = get_object_or_404(Question, slug=slug)
    answer_form = get_answer_form(question, request.user)
    paginator = Paginator(question.answers.all().order_by('-is_accepted', 'created_at'), 10)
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

    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

    def get_success_url(self):
        return reverse('main:question-list')


@login_required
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
        return None
    return AnswerForm()


def tag_detail_view(request, slug):
    tag = Question.tags.get(slug=slug)
    questions = Question.objects.filter(tags=tag)
    context = {'questions': questions, 'tag': tag}
    return render(request, 'main/question_list.html', context)


@require_POST
@login_required
def accept_answer_view(request, answer_id):
    answer = get_object_or_404(Answer, pk=answer_id, question__user=request.user)
    Answer.objects.filter(question=answer.question).update(is_accepted=False)
    answer.is_accepted = True
    answer.save(update_fields=['is_accepted'])
    return render(request, 'main/partials/answer.html', {'answer': answer})


@require_POST
@login_required
def answer_vote_view(request, answer_id, vote_type):
    answer = get_object_or_404(Answer, pk=answer_id)

    existing = AnswerVote.objects.filter(answer=answer, user=request.user).first()
    if existing:
        if existing.vote_type == vote_type:
            existing.delete()
        else:
            existing.vote_type = vote_type
            existing.save(update_fields=['vote_type'])
    else:
        AnswerVote.objects.create(
            answer=answer,
            user=request.user,
            vote_type=vote_type,
        )

    return render(request, 'main/partials/answer.html', {'answer': answer})
