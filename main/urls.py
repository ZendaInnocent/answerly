from django.urls import path

from . import views

app_name = 'main'

urlpatterns = [
    path(
        '',
        views.QuestionListView.as_view(),
        name='question-list',
    ),
    path(
        'ask/',
        views.QuestionAskView.as_view(),
        name='ask-question',
    ),
    path(
        'question/<slug:slug>/',
        views.question_detail_view,
        name='question-detail',
    ),
    path(
        'question/<slug:slug>/answer/',
        views.answer_create_update_view,
        name='answer-question',
    ),
    path(
        'tag/<slug:slug>/',
        views.tag_detail_view,
        name='tag-detail',
    ),
    # for htmx
    path('vote/<int:answer_id>/<str:vote_type>/', views.answer_vote_view, name='answer-vote'),
    path('accept/<int:answer_id>/', views.accept_answer_view, name='accept-answer'),
]
