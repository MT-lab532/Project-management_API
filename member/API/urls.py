from django.urls import path
from .views import memberlist
urlpatterns = [
    path('',memberlist, name ="member")
]
    