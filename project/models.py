from django.db import models

from client.models import Client

# Create your models here.
class Project(models.Model):
    name = models.CharField(max_length=200, verbose_name="project name")
    description = models.TextField()
    start_at = models.DateField()
    client = models.ForeignKey(Client, on_delete=models.RESTRICT)
    is_completed = models.BooleanField()
    created_at = models.DateTimeField(auto_now_add=True)
    modified_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name