from django.urls import path

from . import views

app_name = 'main'

urlpatterns = [
    path('', views.index, name='index'),
    path(
        'questions/',
        views.QuestionListView.as_view(),
        name='questions-list',
    ),
    path(
        'questions/ask/',
        views.QuestionAskView.as_view(),
        name='ask-question',
    ),
    path(
        'questions/<slug:slug>/',
        views.QuestionDetailView.as_view(),
        name='question-detail',
    ),
    path(
        'questions/<slug:slug>/answer/',
        views.create_answer,
        name='answer-question',
    ),
]
