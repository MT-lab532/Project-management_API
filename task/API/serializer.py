from rest_framework import serializers

from project.models import Project
from task.models import Task
from rest_framework.validators import ValidationError

class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = '__all__'



    def validate_project(self, project):
        data = Project.objects.get(id=project.id)
        print("------------------>",data.is_completed)
        if data.is_completed:
            raise ValidationError("Project is already completed")
        return project
    
    def validation(self, data):
        Project = data.get('project')
        User = data.get
        print(data)
        Projectmember = ProjectMembership.object.filter (Project, user=user).exist()
        if not ProjectMembership:
            raise ValidationError(f"{User} is not member of {Project} ")
        return data

