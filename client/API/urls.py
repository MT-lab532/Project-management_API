from django.urls import path
from .views import clientlist,create_client
urlpatterns = [
    path('',clientlist, name="client"),
    path('create',create_client, name="client-create")
]