# Access Control Log API

A Django-based REST API for logging and managing door access events. This project simulates a simple access control system where card-based door access attempts are logged and can be queried through RESTful endpoints.

## Features

- **CRUD Operations**: Full Create, Read, Update, Delete functionality for access logs
- **REST API**: Built with Django Rest Framework (DRF)
- **Signal Integration**: Automatic logging to external file using Django signals and subprocess
- **Filtering**: Filter access logs by card ID
- **Unit Tests**: Comprehensive test coverage for models, API endpoints, and signals
- **Git Version Control**: Proper branching strategy with development and main branches

## Requirements

- Python 3.8+
- Django 4.2+
- Django Rest Framework 3.14+

## Project Structure

```
Int/
├── access_control/              # Main Django app
│   ├── migrations/              # Database migrations
│   ├── models.py                # AccessLog model
│   ├── serializers.py           # DRF serializers
│   ├── views.py                 # API views
│   ├── urls.py                  # App URL configuration
│   ├── signals.py               # Signal handlers for logging
│   ├── tests.py                 # Unit tests
│   └── apps.py                  # App configuration
├── access_control_system/       # Django project configuration
│   ├── settings.py              # Project settings
│   ├── urls.py                  # Main URL configuration
│   └── wsgi.py                  # WSGI configuration
├── manage.py                    # Django management script
├── system_events.log            # External log file (auto-generated)
├── .gitignore                   # Git ignore rules
└── README.md                    # This file
```

## Installation & Setup

### 1. Clone the repository

```bash
git clone <repository-url>
cd Int
```

### 2. Create a virtual environment (recommended)

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install django djangorestframework
```

### 4. Run migrations

```bash
python manage.py migrate
```

### 5. Create a superuser (optional, for admin access)

```bash
python manage.py createsuperuser
```

### 6. Run the development server

```bash
python manage.py runserver
```

The API will be available at `http://127.0.0.1:8000/api/`

## API Endpoints

### Base URL: `/api/logs/`

| Method | Endpoint | Description | Status Code |
|--------|----------|-------------|-------------|
| POST | `/api/logs/` | Create a new access log | 201 Created |
| GET | `/api/logs/` | List all access logs | 200 OK |
| GET | `/api/logs/<id>/` | Retrieve specific access log | 200 OK |
| PUT | `/api/logs/<id>/` | Update access log | 200 OK |
| DELETE | `/api/logs/<id>/` | Delete access log | 204 No Content |

### Request/Response Examples

#### Create Access Log (POST)

**Request:**
```json
POST /api/logs/
{
    "card_id": "C1001",
    "door_name": "Main Entrance",
    "access_granted": true
}
```

**Response:**
```json
{
    "id": 1,
    "card_id": "C1001",
    "door_name": "Main Entrance",
    "access_granted": true,
    "timestamp": "2025-09-23T10:35:15.123456Z"
}
```

#### List All Access Logs (GET)

**Request:**
```bash
GET /api/logs/
```

**Response:**
```json
[
    {
        "id": 1,
        "card_id": "C1001",
        "door_name": "Main Entrance",
        "access_granted": true,
        "timestamp": "2025-09-23T10:35:15.123456Z"
    },
    {
        "id": 2,
        "card_id": "C1002",
        "door_name": "Back Door",
        "access_granted": false,
        "timestamp": "2025-09-23T10:36:20.654321Z"
    }
]
```

#### Filter by Card ID (GET)

**Request:**
```bash
GET /api/logs/?card_id=C1001
```

#### Retrieve Single Log (GET)

**Request:**
```bash
GET /api/logs/1/
```

#### Update Access Log (PUT)

**Request:**
```json
PUT /api/logs/1/
{
    "card_id": "C1003",
    "door_name": "Side Entrance",
    "access_granted": false
}
```

**Note:** The `timestamp` field is read-only and cannot be updated.

#### Delete Access Log (DELETE)

**Request:**
```bash
DELETE /api/logs/1/
```

**Response:** 204 No Content

## Signal Integration & External Logging

The application uses Django signals to automatically log events to an external file (`system_events.log`) using Python's `subprocess` module.

### Create Event Example:
```
[2025-09-23 10:35:15] - CREATE: Access log created for card C1001. Status: GRANTED.
```

### Delete Event Example:
```
[2025-09-23 10:38:00] - DELETE: Access log (ID: 15) for card C1001 was deleted.
```

## Running Tests

Run the comprehensive test suite:

```bash
python manage.py test access_control
```

Test coverage includes:
- Model creation and validation
- All CRUD API endpoints
- Card ID filtering
- Read-only timestamp field
- Signal-based logging

## Data Model

### AccessLog Model

| Field | Type | Description |
|-------|------|-------------|
| id | Integer (PK) | Auto-generated primary key |
| card_id | CharField | Unique card identifier (e.g., "C1001") |
| door_name | CharField | Name of the door (e.g., "Main Entrance") |
| access_granted | BooleanField | True if access granted, False if denied |
| timestamp | DateTimeField | Auto-generated timestamp (read-only) |

## Git Workflow

This project follows a branching strategy:

1. **development branch**: All development work is done here
2. **main branch**: Production-ready code after merging from development

To view branch history:
```bash
git log --all --graph --oneline
```

## Docker Support (Bonus)

A Dockerfile is included for containerization.

### Build the Docker image:
```bash
docker build -t access-control-api .
```

### Run the container:
```bash
docker run -p 8000:8000 access-control-api
```

## Development

### Adding new features

1. Create a new branch from development:
   ```bash
   git checkout development
   git pull origin development
   git checkout -b feature/your-feature-name
   ```

2. Make your changes and commit:
   ```bash
   git add .
   git commit -m "Add your feature description"
   ```

3. Merge back to development:
   ```bash
   git checkout development
   git merge feature/your-feature-name
   ```

## Troubleshooting

### Issue: Module not found error
**Solution:** Make sure you've installed all dependencies:
```bash
pip install django djangorestframework
```

### Issue: Database errors
**Solution:** Run migrations:
```bash
python manage.py migrate
```

### Issue: Port already in use
**Solution:** Specify a different port:
```bash
python manage.py runserver 8080
```

## License

This project is created for technical assessment purposes.

## Author

Developer - Sicunet Technical Task

## Contact

For questions or issues, please contact the development team.
