# Django Student Management API

A beginner-friendly Student Management REST API built using **Python, Django, Django REST Framework, and PostgreSQL**. This project demonstrates CRUD operations, data validation, database integration, and API testing using Postman.

## 1. Project Overview

The Student Management API allows users to manage student records through REST API endpoints.

The API supports:

- Create a new student.
- Retrieve all students.
- Retrieve an individual student.
- Update student details.
- Partially update student details.
- Delete a student record.
- Validate student information before saving it.

## 2. Technologies Used

- Python
- Django
- Django REST Framework
- PostgreSQL
- python-dotenv
- Postman
- Git and GitHub

## 3. Project Structure

```text
Django-Student-API/
│
├── .gitignore
├── .postman/
│   └── resources.yaml
│
├── config/
│   ├── .env.example
│   ├── manage.py
│   ├── test_connection.py
│   ├── create.py
│   │
│   ├── config/
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   └── students/
│       ├── migrations/
│       ├── admin.py
│       ├── apps.py
│       ├── models.py
│       ├── serializers.py
│       ├── tests.py
│       ├── urls.py
│       └── views.py
│
└── postman/
    ├── collections/
    │   └── Student Management API/
    └── globals/
```

## 4. Features

### Student Management

Each student record contains:

| Field | Description |
|---|---|
| id | Automatically generated student ID |
| name | Student name |
| email | Unique email address |
| age | Student age |
| course | Student course |

### Data Validation

The API includes validation rules:

- Student age must be at least 18.
- Students enrolling in the Python Full Stack course must be at least 21.
- Email addresses must be valid.
- Duplicate email addresses are not allowed.
- Required fields must be provided when creating a student.

Invalid data returns an appropriate validation error response.

## 5. Installation and Setup

### Prerequisites

Install the following software:

1. Python
2. PostgreSQL
3. Git
4. Postman

### Step 1: Clone the repository

```bash
git clone https://github.com/Goutham-Blackroth/Django-Student-API.git
```

Move into the project directory:

```bash
cd Django-Student-API
```

### Step 2: Create a virtual environment

```bash
py -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
py -m pip install Django djangorestframework psycopg[binary] python-dotenv
```

### Step 4: Configure environment variables

Navigate into the Django configuration directory:

```bash
cd config
```

Create a copy of `.env.example` and name it `.env`.

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

Open `.env` and configure your own values:

```env
DJANGO_SECRET_KEY=your_secret_key
DEBUG=True

DB_NAME=students_db
DB_USER=postgres
DB_PASSWORD=your_postgres_password
DB_HOST=127.0.0.1
DB_PORT=5432
```

Replace the example values with your actual local configuration.

**Important:** Never upload your `.env` file or share your database password or Django secret key publicly.

### Step 5: Create the PostgreSQL database

Open PostgreSQL or pgAdmin and create a database named:

```sql
CREATE DATABASE students_db;
```

Make sure the database credentials in `.env` match your PostgreSQL configuration.

### Step 6: Apply migrations

```bash
py manage.py migrate
```

### Step 7: Start the development server

```bash
py manage.py runserver
```

The API server will be available at:

http://127.0.0.1:8000/

## 6. API Endpoints

Base URL:

```text
http://127.0.0.1:8000/api/students/
```

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/students/` | Retrieve all students |
| POST | `/api/students/` | Create a student |
| GET | `/api/students/{id}/` | Retrieve an individual student |
| PUT | `/api/students/{id}/` | Update all student fields |
| PATCH | `/api/students/{id}/` | Partially update student details |
| DELETE | `/api/students/{id}/` | Delete a student |

### Example JSON Request

```json
{
    "name": "Rahul",
    "email": "rahul@example.com",
    "age": 22,
    "course": "Python Full Stack"
}
```

### Common HTTP Status Codes

| Status | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 204 | No Content |
| 400 | Bad Request |
| 404 | Not Found |
| 405 | Method Not Allowed |

## 7. API Testing Using Postman

The repository includes a Postman collection containing six CRUD requests:

1. Create new student.
2. Get all students.
3. Get individual student.
4. Update student details (PUT).
5. Partially update student details (PATCH).
6. Delete student.

### Testing Instructions

1. Open Postman.
2. Import the Student Management API collection from the repository.
3. Start the Django development server.
4. Use `http://127.0.0.1:8000/api/students/` as the base endpoint.
5. Execute each request and verify the response status and data.

The collection can be found inside:

```text
postman/collections/Student Management API/
```

## 8. Security and Environment Configuration

This project uses environment variables to protect sensitive configuration.

The following files are excluded from Git:

- `.env`
- SQLite database files
- Python cache files
- Virtual environments

The `.env.example` file is included to help other developers configure their own environments.

## 9. Learning Objectives

This project demonstrates practical experience with:

- Python backend development.
- Django project and application structure.
- Django REST Framework.
- REST API development.
- CRUD operations.
- Model and serializer validation.
- PostgreSQL database integration.
- Environment variable management.
- API testing with Postman.
- Git and GitHub version control.

## 10. Author

**Goutham-Blackroth**

GitHub: https://github.com/Goutham-Blackroth

---

*This project was developed as part of a practical Python backend learning journey.*
