from django.conf import settings
from django.db import models
from django.urls import reverse
from django.utils import timezone


class Note(models.Model):

    class Priority(models.TextChoices):
        HIGH = 'WA', 'Wazne'
        MEDIUM = 'SR', 'Srednie'
        LOW = 'MA', 'Malo wazne'

    title = models.CharField(max_length=250)
    body = models.TextField()
    priority = models.CharField(
        max_length=2,
        choices=Priority.choices,
        default=Priority.MEDIUM
    )

    created = models.DateTimeField(default=timezone.now)

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notes'
    )

    class Meta:
        ordering = ['priority', '-created']
        indexes = [models.Index(fields=['priority', '-created'])]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('blog:note_detail', args=[self.id])
