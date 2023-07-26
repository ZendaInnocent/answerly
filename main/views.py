from django.contrib.auth.mixins import LoginRequiredMixin
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.views.generic import CreateView, DetailView, ListView

from .forms import AnswerForm, QuestionForm
from .models import Answer, Question


class QuestionListView(ListView):
    model = Question


class QuestionDetailView(DetailView):
    model = Question

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['answer_form'] = AnswerForm(
            initial={
                'question': self.model.id,
                'user': self.request.user.id,
            }
        )
        return context


class QuestionAskView(LoginRequiredMixin, CreateView):
    form_class = QuestionForm
    template_name = 'main/ask_question.html'

    def get_initial(self):
        return {
            'user': self.request.user,
        }


def create_answer(request, slug):
    question = get_object_or_404(Question, slug=slug)
    if request.method == 'POST':
        Answer.objects.create(
            question=question,
            user=request.user,
            text=request.POST.get('text'),
        )
        return HttpResponse(status=204)
