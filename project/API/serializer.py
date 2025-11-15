from rest_framework import serializers


from project.models import Project


class ProjectSerializer(serializers.ModelSerializer0):
    class Meta:
         model = Project
         fields = '__all__'
         