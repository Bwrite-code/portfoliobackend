from django.contrib import admin
from .models import Publication

@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ('title', 'journal', 'publication_date', 'featured')
    list_filter = ('journal', 'featured', 'publication_date')
    search_fields = ('title', 'authors', 'abstract')
    date_hierarchy = 'publication_date'