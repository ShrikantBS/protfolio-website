from rest_framework import serializers
from .models import Project

class ProjectSerializer(serializers.ModelSerializer):
    # Convert comma-separated string to an array cleaner for frontend consumption
    tech_stack = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = ['id', 'title', 'description', 'tech_stack', 'github_url', 'live_url', 'created_at']

    def get_tech_stack(self, obj):
        return [tech.strip() for tech in obj.technologies.split(',') if tech.strip()]