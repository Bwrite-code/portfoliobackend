from rest_framework import serializers
from .models import Publication

class PublicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Publication
        fields = [
            'id', 'title', 'authors', 'journal', 'publication_date',
            'abstract', 'doi', 'url', 'pdf', 'featured', 
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']