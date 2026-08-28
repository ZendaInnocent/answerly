import pytest
from django.contrib.auth.models import User
from django.db import IntegrityError, transaction

from ..models import Answer, AnswerVote, Question


@pytest.mark.django_db
class TestQuestion:
    def test_create_question(self):
        user = User.objects.create_user(username='testuser', password='pass')
        question = Question.objects.create(
            title='Test Question',
            text='Test text',
            user=user,
        )
        assert question.slug == 'test-question'
        assert str(question) == 'Test Question'

    def test_slug_auto_populated(self):
        user = User.objects.create_user(username='testuser', password='pass')
        question = Question.objects.create(
            title='How to code in Python?',
            text='Some text',
            user=user,
        )
        assert question.slug == 'how-to-code-in-python'

    def test_slug_collision_appends_suffix(self):
        user = User.objects.create_user(username='testuser', password='pass')
        Question.objects.create(title='Duplicate Title', text='First', user=user)
        q2 = Question.objects.create(title='Duplicate Title', text='Second', user=user)
        assert q2.slug == 'duplicate-title-1'

    def test_get_absolute_url(self):
        user = User.objects.create_user(username='testuser', password='pass')
        question = Question.objects.create(
            title='Test Question',
            text='Test text',
            user=user,
        )
        url = question.get_absolute_url()
        assert url == f'/question/{question.slug}/'


@pytest.mark.django_db
class TestAnswer:
    def test_create_answer(self):
        user = User.objects.create_user(username='testuser', password='pass')
        question = Question.objects.create(
            title='Test Question',
            text='Test text',
            user=user,
        )
        answer = Answer.objects.create(
            text='Test answer',
            user=user,
            question=question,
        )
        assert answer.question == question
        assert not answer.is_accepted


@pytest.mark.django_db
class TestAnswerVote:
    def test_create_upvote(self):
        user = User.objects.create_user(username='testuser', password='pass')
        question = Question.objects.create(
            title='Test Question',
            text='Test text',
            user=user,
        )
        answer = Answer.objects.create(
            text='Test answer',
            user=user,
            question=question,
        )
        vote = AnswerVote.objects.create(
            answer=answer,
            user=user,
            vote_type='up',
        )
        assert vote.vote_type == 'up'

    def test_unique_vote_per_user_per_answer(self):
        user = User.objects.create_user(username='testuser', password='pass')
        user2 = User.objects.create_user(username='testuser2', password='pass')
        question = Question.objects.create(
            title='Test Question',
            text='Test text',
            user=user,
        )
        answer = Answer.objects.create(
            text='Test answer',
            user=user,
            question=question,
        )
        AnswerVote.objects.create(answer=answer, user=user, vote_type='up')
        with transaction.atomic():
            with pytest.raises(IntegrityError):
                AnswerVote.objects.create(answer=answer, user=user, vote_type='up')
        vote2 = AnswerVote.objects.create(answer=answer, user=user2, vote_type='up')
        assert vote2.vote_type == 'up'
