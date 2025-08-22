from rest_framework import viewsets, filters
from .models import Project, Technology
from .serializers import ProjectSerializer, TechnologySerializer

class ProjectViewSet(viewsets.ModelViewSet):
    """ViewSet for viewing and editing Project instances"""
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer
    lookup_field = 'slug'
    filter_backends = [filters.SearchFilter]
    search_fields = ['title', 'description', 'category']
    
    def get_queryset(self):
        queryset = Project.objects.all()
        category = self.request.query_params.get('category', None)
        
        if category and category != 'all':
            queryset = queryset.filter(category=category)
            
        return queryset

class TechnologyViewSet(viewsets.ModelViewSet):
    """ViewSet for viewing and editing Technology instances"""
    queryset = Technology.objects.all()
    serializer_class = TechnologySerializer