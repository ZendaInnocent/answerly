from django.urls import path

from . import views

app_name = 'main'

urlpatterns = [
    path(
        '',
        views.QuestionListView.as_view(),
        name='questions-list',
    ),
    path(
        'ask/',
        views.QuestionAskView.as_view(),
        name='ask-question',
    ),
    path(
        '<slug:slug>/',
        views.QuestionDetailView.as_view(),
        name='question-detail',
    ),
    path(
        '<slug:slug>/answer/',
        views.create_answer,
        name='answer-question',
    ),
]
