from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    path('admin/', admin.site.urls),

    # API routes
    path('api/projects/', include('projects.urls')),
    path('api/research/', include('research.urls')),
    path('api/contact/', include('contact.urls')),

    # Catch-all for React frontend (non-API routes)
    re_path(r'^(?!api/).*$', TemplateView.as_view(template_name="index.html")),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
