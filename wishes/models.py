from django.db import models
from django.contrib.auth.models import User


class Wish(models.Model):

    STATUS_CHOICES = [
        ('pending', 'Current Wish'),
        ('achieved', 'I Made It 🎉'),
    ]

    title = models.CharField(
        max_length=200
    )

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title