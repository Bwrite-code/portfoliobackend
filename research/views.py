from rest_framework import viewsets, filters
from .models import Publication
from .serializers import PublicationSerializer

class PublicationViewSet(viewsets.ModelViewSet):
    """ViewSet for viewing and editing Publication instances"""
    queryset = Publication.objects.all()
    serializer_class = PublicationSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['title', 'authors', 'abstract', 'journal']
    ordering_fields = ['publication_date', 'created_at']
    
    def get_queryset(self):
        queryset = Publication.objects.all()
        featured = self.request.query_params.get('featured', None)
        
        if featured and featured.lower() == 'true':
            queryset = queryset.filter(featured=True)
            
        return queryset