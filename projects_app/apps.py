from django.apps import AppConfig


class ProjectsAppConfig(AppConfig):
    name = 'projects_app'
    
from django.shortcuts import render

def home(request):
    return render(request, 'index.html')