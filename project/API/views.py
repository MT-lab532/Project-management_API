from django.shortcuts import get_object_or_404
from rest_framework.generics import GenericAPIViews
from project.models import Project 
from project.api.serializer import projectserializer
from rest_framework.response import Response
from rest_framework import status

class projectViews(GenericAPIViews):
     queryset = Project



     def get(self, request, *args, **Kwargs):
          project= project.object.all()
          serializer = projectserializer(project, many=True)
          return Response(serializer.data, status.HTTP_200_ok)



          