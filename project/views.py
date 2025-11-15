import re

import requests

from django.shortcuts import render

# Create your views here.
def project_list(reques):
    
    pass

url  ="http://localhost:8000/api/project"
r =requests.get(Url = url )
data = r.json()
context = {
    "data": data
}
return render (request,'project.html', context)


# Cors header Errer