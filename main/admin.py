from django.contrib import admin

from .models import Answer, Question


class AnswerInline(admin.TabularInline):
    model = Answer


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = [
        'title',
        'text',
        'user',
        'created_at',
        'updated_at',
    ]
    prepopulated_fields = {
        'slug': ['title'],
    }
    ordering = [
        '-created_at',
    ]
    search_fields = [
        'title',
        'text',
    ]
    inlines = [
        AnswerInline,
    ]
