from django.shortcuts import render
from rest_framework import generics
from .models import Project
from .serializers import ProjectSerializer

class ProjectListAPIView(generics.ListAPIView):
    """
    Read-only API endpoint to retrieve all projects for your public portfolio grid.
    """
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
