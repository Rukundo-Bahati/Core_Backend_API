# System Data Ingestion API (Django + DRF + PostgreSQL)

A foundational backend API to ingest system data from client endpoints (agents). Agents authenticate using JWT and POST system snapshots that include installed software and running processes.

### Tech Stack
- Python 3.10+
- Django 5
- Django REST Framework (DRF)
- djangorestframework-simplejwt (JWT auth)
- PostgreSQL


## Overview
- `Agent`: Represents a Windows system/endpoint identified by a unique `agent_id` (e.g., hostname).
- `SystemSnapshot`: Captures a timestamped snapshot of system data for an agent. Uses PostgreSQL JSON to store arbitrary structured data (installed software, running processes, services, etc.).
- Auth: JWT via `djangorestframework-simplejwt`. Agents (or a service account) use a Django user’s credentials to obtain a JWT and send snapshots.


## Project Structure
- `core/` – Django project config and global settings
- `ingest/` – App containing models, views, and routes for the ingestion API
- `core/settings.py` – DRF, JWT, and PostgreSQL configuration

Key endpoints:
- `POST /api/token/` – Get JWT access and refresh tokens
- `POST /api/token/refresh/` – Refresh access token
- `POST /api/snapshot/` – Ingest a system snapshot (JWT required)


## Models
- `ingest.models.Agent`
  - `agent_id` (CharField, unique)
  - `hostname` (optional)
  - `created_at` (auto)
- `ingest.models.SystemSnapshot`
  - `agent` (ForeignKey to Agent)
  - `timestamp` (auto)
  - `data` (PostgreSQL JSON field)


## Prerequisites
- Python 3.10+
- PostgreSQL 13+
- Optional: `git`, `curl`, and Postman/Insomnia for testing


## Setup
1) Clone and create a virtual environment
```bash
# from the project root
git clone https://github.com/Rukundo-Bahati/Core_Backend_API.git

cd Core_Backend_API

# from the project root
python -m venv venv
# Windows PowerShell
venv\\Scripts\\Activate.ps1
# Windows Git Bash
source venv/Scripts/activate
# macOS/Linux
# source venv/bin/activate
```

2) Install dependencies
```bash
pip install -r requirements.txt
```

3) Configure PostgreSQL
- Create a database and user (if not already created):
```sql
CREATE DATABASE systemdata;
CREATE USER postgres WITH ENCRYPTED PASSWORD 'postgres';
GRANT ALL PRIVILEGES ON DATABASE systemdata TO postgres;
```
- Update `core/settings.py` if your DB name/user/password/host/port differ:
```python
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'systemdata',
        'USER': 'postgres',
        'PASSWORD': 'postgres',
        'HOST': 'localhost',
        'PORT': '5432',
    }
}
```

4) Run migrations and create a superuser
```bash
python manage.py makemigrations ingest
python manage.py migrate
python manage.py createsuperuser
```

5) Run the dev server
```bash
python manage.py runserver
```
Server will be available at `http://127.0.0.1:8000/`.


## Authentication (JWT)
1) Obtain tokens using your Django user’s credentials:
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "<your_username>", "password": "<your_password>"}'
```
Response (example):
```json
{
  "refresh": "<refresh_token>",
  "access": "<access_token>"
}
```

2) Refresh access token:
```bash
curl -X POST http://127.0.0.1:8000/api/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh": "<refresh_token>"}'
```


## Ingest a System Snapshot
Endpoint: `POST /api/snapshot/`

Headers:
- `Authorization: Bearer <access_token>`
- `Content-Type: application/json`

Body example:
```json
{
  "agent_id": "hostname-123",
  "snapshot_data": {
    "installed_software": [
      {"name": "7-Zip", "version": "23.01"},
      {"name": "Google Chrome", "version": "126.0"}
    ],
    "running_processes": [
      {"pid": 1234, "name": "chrome.exe"},
      {"pid": 5678, "name": "explorer.exe"}
    ],
    "services": [
      {"name": "Spooler", "status": "running"},
      {"name": "WinDefend", "status": "running"}
    ]
  }
}
```

cURL example:
```bash
curl -X POST http://127.0.0.1:8000/api/snapshot/ \
  -H "Authorization: Bearer <access_token>" \
  -H "Content-Type: application/json" \
  -d '{
    "agent_id": "hostname-123",
    "snapshot_data": {
      "installed_software": [
        {"name": "7-Zip", "version": "23.01"},
        {"name": "Google Chrome", "version": "126.0"}
      ],
      "running_processes": [
        {"pid": 1234, "name": "chrome.exe"},
        {"pid": 5678, "name": "explorer.exe"}
      ],
      "services": [
        {"name": "Spooler", "status": "running"},
        {"name": "WinDefend", "status": "running"}
      ]
    }
  }'
```
Expected response:
```json
{
  "message": "Snapshot ingested successfully.",
  "snapshot_id": 1
}
```


## How to Verify It Works
- API returns HTTP 201 with `snapshot_id` when posting valid data with a valid JWT
- In Django Admin (`/admin/`):
  - You should see a new `Agent` for the `agent_id` (created automatically if it does not exist)
  - Under `SystemSnapshots`, you should see a new entry with `timestamp` and the provided JSON `data`


## Error Cases
- 401 Unauthorized: Missing or invalid JWT in `Authorization` header
- 400 Bad Request: Missing `agent_id` or `snapshot_data`


## Admin Access
```bash
python manage.py createsuperuser
# then visit http://127.0.0.1:8000/admin/
```


## Release Notes Template (for GitHub)
Version: `v0.1.0` – Foundational API Prototype
- Added models: `Agent`, `SystemSnapshot`
- Implemented JWT auth endpoints (`/api/token/`, `/api/token/refresh/`)
- Implemented snapshot ingestion endpoint (`POST /api/snapshot/`)
- Configured PostgreSQL
- Added admin registrations
- Included setup and testing instructions in README


## Troubleshooting
- If migrations fail, ensure PostgreSQL is running and credentials are correct in `core/settings.py`.
- Ensure `psycopg2-binary` is installed (`pip install -r requirements.txt`).
- If JWT requests fail, confirm your Django user credentials and the `Authorization: Bearer <token>` header.


## License
Prototype for demonstration purposes.
