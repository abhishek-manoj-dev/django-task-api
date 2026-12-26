# Django Task API

A small REST API for managing tasks, built with Django and Django REST Framework.

I made this project to practice building clean APIs: models, serializers, viewsets, routing, and basic authentication/permissions.

## Features
- Create, read, update and delete tasks
- Mark tasks as completed
- Filter tasks by status (`?completed=true`)
- Only the owner can see and edit their own tasks
- Token/session authentication using DRF defaults

## Tech used
- Python
- Django
- Django REST Framework
- SQLite (for local development)

## API endpoints
| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/tasks/` | List my tasks |
| POST | `/api/tasks/` | Create a task |
| GET | `/api/tasks/{id}/` | Get one task |
| PUT/PATCH | `/api/tasks/{id}/` | Update a task |
| DELETE | `/api/tasks/{id}/` | Delete a task |

## Run locally
```bash
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Then open http://127.0.0.1:8000/api/tasks/

## What I learned
- How DRF serializers convert models to JSON
- How viewsets and routers reduce repeated CRUD code
- How to restrict querysets so users only access their own data
- Why `select_related` helps avoid extra database queries

## Author
Abhishek Manoj — Software Engineer, Kerala, India
LinkedIn: https://www.linkedin.com/in/abhishek-manoj-918495448/
