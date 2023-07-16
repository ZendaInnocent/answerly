from django.contrib import admin

from .models import Answer, Question


class AnswerInline(admin.TabularInline):
    model = Answer


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ['title']}
    ordering = ['createdAt']
    search_fields = ['text']
    inlines = [
        AnswerInline,
    ]
