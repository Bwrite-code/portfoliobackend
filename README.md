# Portfolio Website Backend

This is the Django backend for the portfolio website. It provides API endpoints for projects, research publications, and contact form submissions.

## Project Structure

The backend is organized into the following apps:

- **projects**: Manages portfolio projects data
- **research**: Handles research publications
- **contact**: Processes contact form submissions

## Setup Instructions

### Prerequisites

- Python 3.8+
- pip (Python package manager)

### Installation

1. Clone the repository

2. Create a virtual environment:
   ```
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows: `venv\Scripts\activate`
   - macOS/Linux: `source venv/bin/activate`

4. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

5. Apply migrations:
   ```
   python manage.py migrate
   ```

6. Create a superuser for admin access:
   ```
   python manage.py createsuperuser
   ```

7. Run the development server:
   ```
   python manage.py runserver
   ```

## API Endpoints

### Projects

- `GET /api/projects/` - List all projects
- `GET /api/projects/?category=web-dev` - Filter projects by category
- `GET /api/projects/{slug}/` - Get project details
- `GET /api/projects/technologies/` - List all technologies

### Research

- `GET /api/research/` - List all publications
- `GET /api/research/?featured=true` - Get featured publications
- `GET /api/research/{id}/` - Get publication details

### Contact

- `POST /api/contact/` - Submit contact form

## Frontend Integration

The backend is designed to work with the React frontend. The CORS settings are configured to allow requests from the frontend development server running on `http://localhost:5173`.

## Environment Variables

Create a `.env` file in the project root with the following variables:

```
SECRET_KEY=your_secret_key
DEBUG=True
ADMIN_EMAIL=your_email@example.com
DEFAULT_FROM_EMAIL=noreply@example.com
```

## Deployment

For production deployment:

1. Set `DEBUG=False` in the `.env` file
2. Configure a production database
3. Set up static files serving
4. Configure a proper email backend