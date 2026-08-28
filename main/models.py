from django.contrib.auth import get_user_model
from django.db import models
from django.urls import reverse
from django.utils.text import slugify
from taggit.managers import TaggableManager

User = get_user_model()


class Question(models.Model):
    slug = models.CharField(max_length=140, unique=True)
    title = models.CharField(max_length=140)
    text = models.TextField()
    user = models.ForeignKey(to=User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    tags = TaggableManager()

    class Meta:
        ordering = [
            '-created_at',
        ]

    def __str__(self):
        return self.title

    @property
    def total_votes(self):
        return AnswerVote.objects.filter(answer__question=self).count()

    def get_absolute_url(self):
        return reverse(
            'main:question-detail',
            kwargs={'slug': self.slug},
        )

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
            suffix = 1
            while Question.objects.filter(slug=self.slug).exclude(pk=self.pk).exists():
                self.slug = f'{slugify(self.title)}-{suffix}'
                suffix += 1
        return super().save(*args, **kwargs)


class Answer(models.Model):
    text = models.TextField()
    user = models.ForeignKey(to=User, on_delete=models.CASCADE)
    question = models.ForeignKey(
        Question, on_delete=models.CASCADE, related_name='answers'
    )
    is_accepted = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = [
            'created_at',
        ]

    @property
    def net_votes(self):
        return self.votes.filter(vote_type='up').count() - self.votes.filter(vote_type='down').count()


class AnswerVote(models.Model):
    VOTE_TYPES = (
        ('up', 'Upvote'),
        ('down', 'Downvote'),
    )
    answer = models.ForeignKey(Answer, on_delete=models.CASCADE, related_name='votes')
    user = models.ForeignKey(to=User, on_delete=models.CASCADE)
    vote_type = models.CharField(max_length=6, choices=VOTE_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['answer', 'user'],
                name='unique_answer_vote_per_user',
            ),
        ]
