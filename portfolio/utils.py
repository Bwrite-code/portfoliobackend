import os
from pathlib import Path
from dotenv import load_dotenv

def load_env_variables():
    """
    Load environment variables from .env file
    """
    env_path = Path(__file__).resolve().parent.parent / '.env'
    load_dotenv(env_path)
    
    # Get environment variables with defaults
    return {
        'SECRET_KEY': os.getenv('SECRET_KEY', 'django-insecure-default-key-for-dev'),
        'DEBUG': os.getenv('DEBUG', 'True'),  # keep as string, parse in settings.py
        'ADMIN_EMAIL': os.getenv('ADMIN_EMAIL', 'admin@example.com'),
        'DEFAULT_FROM_EMAIL': os.getenv('DEFAULT_FROM_EMAIL', 'noreply@example.com'),
        'CORS_ALLOWED_ORIGINS': os.getenv(
            'CORS_ALLOWED_ORIGINS',
            'http://localhost:5173,http://127.0.0.1:5173'
        ).split(','),
    }
