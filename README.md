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
- djangorestframework-simplejwt
- python-dotenv
- Postman
- requests
- Git and GitHub

## 3. Project Structure

```text

Django-Student-API/
│
├── config/
│   ├── manage.py
│   ├── create.py
│   ├── test_connection.py
│   │
│   ├── config/
│   │   ├── __init__.py
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── asgi.py
│   │   └── wsgi.py
│   │
│   ├── accounts/
│   │   ├── migrations/
│   │   ├── __init__.py
│   │   ├── admin.py
│   │   ├── apps.py
│   │   ├── models.py
│   │   ├── serializers.py
│   │   ├── tests.py
│   │   ├── urls.py
│   │   └── views.py
│   │
│   ├── services/
│   │   ├── __init__.py
│   │   └── external_api.py
│   │
│   └── students/
│       ├── migrations/
│       │   ├── 0001_initial.py
│       │   └── __init__.py
│       ├── __init__.py
│       ├── admin.py
│       ├── apps.py
│       ├── models.py
│       ├── permissions.py
│       ├── serializers.py
│       ├── tests.py
│       ├── urls.py
│       └── views.py
│
├── postman/
│   ├── collections/
│   │   ├── Django Student Management API/
│   │   │   ├── Admin & Security/
│   │   │   ├── Authentication/
│   │   │   └── Student CRUD/
│   │   │
│   │   └── Epic 5 - External API Integration Testing/
│   │       ├── TC01 - External Posts - Successful Response.request.yaml
│   │       ├── TC02 - External Posts - User ID 2.request.yaml
│   │       ├── TC03 - External Posts - Missing JWT.request.yaml
│   │       ├── TC04 - External Posts - Invalid User ID.request.yaml
│   │       ├── TC05 - External Posts - Zero User ID.request.yaml
│   │       ├── TC06 - External Posts - Negative User ID.request.yaml
│   │       ├── TC07 - External Posts - Service Failure.request.yaml
│   │       └── TC08 - External Posts - Timeout.request.yaml
│   │
│   ├── documents/
│   ├── environments/
│   ├── flows/
│   ├── globals/
│   ├── mocks/
│   └── specs/
│
├── .gitignore
├── requirements.txt
├── external_api_practice.py
├── timeout_server.py
└── README.md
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

### JWT Authentication

The API uses JSON Web Token (JWT) authentication to secure protected endpoints.

Features include:

- User registration with username, email, and password.
- Secure password hashing using Django's user management system.
- User login to obtain JWT access and refresh tokens.
- Access token refresh when the current token expires.
- JWT token verification.

### Role-Based Authorization

The API implements role-based access control using Django REST Framework permissions.

- Authenticated users can access read-only student endpoints.
- Staff/admin users can create, update, and delete student records.
- Admin-only endpoints are restricted to staff users.
- Unauthorized access attempts return appropriate HTTP error responses.

### External API Integration

The project integrates with the public JSONPlaceholder REST API to retrieve external post data.

Features include:

- Consuming external REST APIs using Python `requests`.
- Implementing a dedicated service layer in `services/external_api.py`.
- Sending GET requests with query parameters.
- Configurable request timeout.
- Validating external API response data.
- Handling connection, HTTP and timeout errors.
- Protecting the external API endpoint using JWT authentication.
- Returning appropriate HTTP status codes for failures.

**External API:** https://jsonplaceholder.typicode.com/posts

**Internal endpoint:**

`GET /api/external-posts/`

Example:

`GET /api/external-posts/?userId=1`

A valid JWT access token is required.

The endpoint returns external posts belonging to the requested user.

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
py -m pip install -r requirements.txt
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

EXTERNAL_API_URL=https://jsonplaceholder.typicode.com/posts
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

### Authentication and Authorization Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| POST | `/api/register/` | Register a new user |
| POST | `/api/token/` | Obtain JWT access and refresh tokens |
| POST | `/api/token/refresh/` | Refresh an access token |
| POST | `/api/token/verify/` | Verify a JWT token |
| GET | `/api/admin-only/` | Access an admin-only endpoint |

### Student Management Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/students/` | Retrieve all students |
| POST | `/api/students/` | Create a student |
| GET | `/api/students/{id}/` | Retrieve an individual student |
| PUT | `/api/students/{id}/` | Update all student fields |
| PATCH | `/api/students/{id}/` | Partially update student details |
| DELETE | `/api/students/{id}/` | Delete a student |

#### External API Integration Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/external-posts/` | Retrieve external posts |
| GET | `/api/external-posts/?userId=1` | Retrieve posts for a specific user |

**Authentication:** JWT Bearer Token required.

**Supported responses:**

| Status | Meaning |
|---|---|
| 200 | External posts retrieved successfully |
| 400 | Invalid userId |
| 401 | Authentication credentials missing or invalid |
| 503 | External service unavailable or request timed out |

### Authorization Rules

- Authenticated users can retrieve student records.
- Only staff/admin users can create, update, or delete student records.
- The admin-only endpoint requires staff-level permissions.
- JWT access tokens are required to access protected endpoints.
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
| 401 | Unauthorized |
| 403 | Forbidden |

## 7. API Testing Using Postman

The project uses Postman to test Student CRUD operations, JWT authentication, and role-based authorization.

### Postman Collection

The `Django Student Management API` collection contains the following folders and requests:

**Authentication**
1. User Registration
2. User Login (JWT)
3. Refresh JWT Token

**Student CRUD**
1. Get All Students
2. Get Individual Student
3. Create Student
4. Update Student (PUT)
5. Partial Update Student (PATCH)
6. Delete Student

**Admin & Security**
1. Admin Only Endpoint
2. Verify JWT Token

### Testing Workflow

1. Start the Django development server.
2. Register a test user using the User Registration endpoint.
3. Login to obtain JWT access and refresh tokens.
4. Use the access token as a Bearer Token to access protected endpoints.
5. Refresh the access token when it expires.
6. Test Student CRUD operations using an admin account.
7. Verify role-based permissions by testing normal-user and admin access.
8. Verify JWT tokens using the token verification endpoint.
9. Check the response status codes and response data.

### Testing Results

The API was tested successfully using Postman.

- User registration returned `201 Created`.
- JWT login and token refresh returned `200 OK`.
- Student retrieval returned `200 OK`.
- Student creation returned `201 Created`.
- Student update and partial update returned `200 OK`.
- Student deletion returned `204 No Content`.
- Normal users were blocked from write operations with `403 Forbidden`.
- Admin users successfully accessed write operations and the admin-only endpoint.
- JWT token verification succeeded with a valid access token.

The Postman collection is organized into Authentication, Student CRUD, and Admin & Security folders.

#### External API Integration Testing

External API integration was tested using Postman and automated Django tests.

Scenarios tested:

- Successful external API response for different user IDs.
- Missing JWT authentication.
- Invalid, zero and negative user IDs.
- External API connection failure.
- External API timeout.
- Safe error responses for external service failures.

Automated testing uses `unittest.mock.patch` to simulate external API failures and timeout scenarios.

The complete Django test suite passed with **27 tests**.

## 8. Security and Environment Configuration

### Environment Variables

This project uses environment variables to protect sensitive configuration.

The following files are excluded from Git:

- `.env`
- SQLite database files
- Python cache files
- Virtual environments

The `.env.example` file is included to help other developers configure their own environments.

### Password Security

- User passwords are stored using Django's built-in password hashing system.
- Password validation is performed during user registration.
- Plain-text passwords are not stored in the database.

### JWT Authentication

- JWT authentication is implemented using Django REST Framework Simple JWT.
- Access tokens are used to authenticate protected API requests.
- Refresh tokens are used to obtain new access tokens.
- Token verification is supported.

### API Permissions

- Authentication is required for protected student endpoints.
- Authenticated users have read-only access to student records.
- Staff/admin users can perform write operations.
- Admin-only endpoints are restricted to staff users.

**Important:** Never upload your `.env` file or share your database password, Django secret key, or JWT tokens publicly.

## 9. Learning Objectives

This project demonstrates practical experience with:

- Python backend development.
- Django project and application structure.
- Django REST Framework.
- REST API development.
- CRUD operations using ModelViewSet.
- Model and serializer validation.
- PostgreSQL database integration.
- Environment variable management.
- JWT Authentication and token management.
- User registration and secure password hashing.
- Role-Based Authorization and permission classes.
- Protected API endpoints.
- Automated API testing using Django REST Framework test tools.
- API testing with Postman.
- HTTP methods, status codes, and error handling.
- Git and GitHub version control.

## 10. Author

**Goutham-Blackroth**

GitHub: https://github.com/Goutham-Blackroth

---

*This project was developed as part of a practical Python backend learning journey.*
