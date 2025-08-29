# Hospital Management System (Django + DRF)

An MVP Hospital Management System built with Django 4.2 and Django REST Framework.

Modules:
- Accounts & Roles (profiles attached to Django users)
- Patients (CRUD)
- Appointments (CRUD)
- EMR Encounters (CRUD)
- Billing (Invoices with nested items)

## Quick Start

1) Clone/download this project and create a virtualenv:
   - python -m venv .venv
   - source .venv/bin/activate  (Windows: .venv\\Scripts\\activate)

2) Install dependencies:
   - pip install -r requirements.txt

3) Configure environment:
   - cp .env.example .env
   - Edit .env (set DJANGO_SECRET_KEY, optional DJANGO_DATABASE_URL for Postgres)
   - Without DJANGO_DATABASE_URL, SQLite is used automatically.

4) Apply migrations and create admin:
   - python manage.py migrate
   - python manage.py createsuperuser

5) Run the server:
   - python manage.py runserver
   - Admin: http://127.0.0.1:8000/admin/
   - Health check: http://127.0.0.1:8000/api/health/

## API Routes (prefix /api/)
- /accounts/users/ (admin read-only)
- /patients/patients/
- /appointments/appointments/
- /emr/encounters/
- /billing/invoices/

Default auth uses session/basic. Use Django Admin to create users and assign roles via the user profile.

## Notes
- Default permissions require authentication; adjust per-view as needed in apps.
- Roles are stored on UserProfile; extend permissions in apps/accounts/permissions.py.
- Add labs, pharmacy, ward/bed management in new apps following this pattern.
