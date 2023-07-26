from django.urls import path

from . import views

app_name = 'main'

urlpatterns = [
    path('', views.question_list, name='questions-list'),
    path('ask/', views.QuestionAskView.as_view(), name='ask-question'),
    path('<slug:slug>/', views.question_detail, name='question-detail'),
]
