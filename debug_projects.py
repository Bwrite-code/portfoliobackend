#!/usr/bin/env python
"""
Debugging script to check if projects are properly stored in the database
and being served by the API.

Run this script from the command line:
python debug_projects.py
"""

import os
import sys
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio.settings')
django.setup()

# Now we can import Django models
from projects.models import Project, Technology
from django.core.serializers import serialize
import json

def print_separator():
    print('\n' + '-' * 80 + '\n')

def check_projects():
    print('\n📋 CHECKING PROJECTS IN DATABASE\n')
    
    # Count projects
    project_count = Project.objects.count()
    print(f'Total projects in database: {project_count}')
    
    if project_count == 0:
        print('\n❌ No projects found in the database!')
        print('Please add projects through the Django admin interface:')
        print('1. Go to http://localhost:8000/admin/')
        print('2. Log in with your superuser credentials')
        print('3. Click on "Projects" under the "Projects" section')
        print('4. Click "Add Project" in the top right corner')
        return
    
    # List all projects
    print('\n📊 PROJECT LIST:')
    for idx, project in enumerate(Project.objects.all(), 1):
        print(f'{idx}. {project.title} (Slug: {project.slug}, Category: {project.category})')
    
    # Check for image files
    print('\n🖼️ CHECKING PROJECT IMAGES:')
    for project in Project.objects.all():
        image_path = project.image.path if project.image else None
        if image_path and os.path.exists(image_path):
            print(f'✅ Image for "{project.title}": {project.image.url} (File exists)')
        else:
            print(f'❌ Image for "{project.title}": {project.image} (File NOT found)')
    
    # Serialize a project to check data structure
    if project_count > 0:
        print_separator()
        print('🔍 SAMPLE PROJECT DATA STRUCTURE:')
        sample_project = Project.objects.first()
        serialized = serialize('json', [sample_project])
        project_data = json.loads(serialized)
        print(json.dumps(project_data, indent=2))

def check_api_endpoint():
    print_separator()
    print('🌐 API ENDPOINT INFORMATION:')
    print('\nProjects API endpoint: http://localhost:8000/api/projects/')
    print('\nTo test the API endpoint manually:')
    print('1. Make sure the Django server is running with: python manage.py runserver')
    print('2. Open a browser and navigate to: http://localhost:8000/api/projects/')
    print('3. You should see a JSON response with your projects data')
    print('\nIf using curl:')
    print('curl http://localhost:8000/api/projects/')

def check_frontend_integration():
    print_separator()
    print('🔄 FRONTEND INTEGRATION CHECKLIST:')
    print('\n1. Ensure the Django backend server is running at http://localhost:8000')
    print('2. Ensure the React frontend server is running (typically at http://localhost:5173)')
    print('3. Check browser console for any errors or warnings')
    print('4. Verify CORS settings in Django settings.py allow requests from frontend origin')
    print('5. Confirm the frontend is correctly handling paginated responses')

def provide_solutions():
    print_separator()
    print('🛠️ POTENTIAL SOLUTIONS:')
    print('\n1. If no projects appear in the database:')
    print('   - Add projects through the Django admin interface')
    print('   - Check for database migration issues with: python manage.py showmigrations')
    
    print('\n2. If projects exist but don\'t appear in the frontend:')
    print('   - Ensure the API endpoint returns data (check with browser or curl)')
    print('   - Check browser console for JavaScript errors')
    print('   - Verify the frontend code correctly handles the API response format')
    print('   - Check for CORS issues in browser console')
    
    print('\n3. If images don\'t appear:')
    print('   - Ensure media files are being served correctly')
    print('   - Check image paths in the database')
    print('   - Verify the frontend constructs image URLs correctly')

if __name__ == '__main__':
    print('\n🔍 PROJECT DEBUGGING TOOL 🔍')
    check_projects()
    check_api_endpoint()
    check_frontend_integration()
    provide_solutions()
    print('\n✅ Debugging complete!\n')