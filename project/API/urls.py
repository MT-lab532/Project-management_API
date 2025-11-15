from django.urls import path 

from project.api.views import ProjectViews


Urlpatterns =[
    path('', ProjectViews.as_views (), name ="Project")
    
]