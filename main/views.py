from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import CreateView, DetailView, ListView

from .forms import AnswerForm, QuestionForm
from .models import Question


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
        return {'user': self.request.user}
