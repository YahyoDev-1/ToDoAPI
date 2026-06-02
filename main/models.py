from django.contrib.auth.models import User
from django.db import models


# Create your models here.

class Task(models.Model):
    class TaskStatus(models.TextChoices):
        NEW = 'NEW', 'New'
        IN_PROGRESS = 'IN_PROGRESS', 'In Progress'
        COMPLETED = 'COMPLETED', 'Completed'
        FAILED = 'FAILED', 'Failed'

    title = models.CharField(max_length=100, db_index=True)
    details = models.TextField(blank=True, null=True, db_index=True)
    status = models.CharField(
        max_length=20,
        choices=TaskStatus.choices,
        default=TaskStatus.NEW,
        db_index=True,
        help_text="The status of the task",
    )
    created_at = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    class Meta:
        ordering = ('-created_at',)
        indexes = [models.Index(fields=['title']),
                   models.Index(fields=['details']),
                   ]
    def __str__(self):
        return f"{self.title}-{self.user.username}"