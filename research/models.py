from django.db import models

class Publication(models.Model):
    """Model for research publications"""
    title = models.CharField(max_length=255)
    authors = models.CharField(max_length=255)
    journal = models.CharField(max_length=255)
    publication_date = models.DateField()
    abstract = models.TextField()
    doi = models.CharField(max_length=100, blank=True)
    url = models.URLField(blank=True)
    pdf = models.FileField(upload_to='publications/', blank=True)
    featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-publication_date']