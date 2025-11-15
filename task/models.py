from project.models import Project
from django.db import models

from project.models import project

# Create your models here.
class Task:
    title=0
    assigned_to = 0
    project = 0
    task_des = 0
    task_type = 0 # make a choice field ie feat, bug, code refactor
    task_status = 0 # make a choice field ie todo, in progress, review done
    priority = 0  # make a choice field ie low, high
    due_date = 0


class TaskType(models.TextChoices):
    FEATURE = "Feature", "Feature"
    BUG = "Bug", "Bug"
    CODE_REFACTOR = "Code Refactor", "Code Refactor"
    RESEARCH = "Research", "Research"


class TaskStatus(models.TextChoices):
    TODO = "To Do", "To Do"
    IN_PROGRESS = "In Progress", "In Progress"
    REVIEW = "Review", "Review"
    DONE = "Done", "Done"


class TaskPriority(models.TextChoices):
    LOW = "Low", "Low"
    NORMAL = "Normal", "Normal"
    HIGH = "High", "High"
    CRITICAL = "Critical", "Critical"


class Task(models.Model):
    title = models.CharField(max_length=100, blank=True, verbose_name="task title")
    assigned_to = models.ForeignKey(User, on_delete=models.RESTRICT)
    project = models.ForeignKey(Project, on_delete=models.RESTRICT)
    # project1 = models.ForeignKey("project.Project", on_delete=models.RESTRICT) optional way to assign foreign relation
    task_des = models.TextField(null=True)
    task_type = models.CharField(max_length=15, choices=TaskType.choices)
    task_status = models.CharField(max_length=15, choices=TaskStatus.choices, default=TaskStatus.TODO)
    priority = models.CharField(max_length=15, choices=TaskPriority.choices, default=TaskPriority.NORMAL)
    due_date = models.DateField()

    def __str__(self):
        return self.title
    
    class TaskComment(models.Model):
    Task = models.ForeignKey(Task, on_delete=models.CASCADE)
    user =  models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    message = models.TextField()


    def __str__(self):
        return f'{self.task}-{self.user}'
