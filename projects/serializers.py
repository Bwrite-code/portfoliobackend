from rest_framework import serializers
from .models import Project, Technology

class TechnologySerializer(serializers.ModelSerializer):
    class Meta:
        model = Technology
        fields = ['id', 'name']

class ProjectSerializer(serializers.ModelSerializer):
    technologies = TechnologySerializer(many=True, read_only=True)
    technology_ids = serializers.PrimaryKeyRelatedField(
        many=True, 
        write_only=True, 
        queryset=Technology.objects.all(),
        source='technologies',
        required=False
    )
    
    class Meta:
        model = Project
        fields = [
            'id', 'title', 'slug', 'category', 'description', 
            'image', 'technologies', 'technology_ids',
            'demo_url', 'featured', 'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']