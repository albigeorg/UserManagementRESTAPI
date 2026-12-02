# User Management REST API

A RESTful User Management System built using **Python, Django, and Django REST Framework** with JWT authentication and role-based authorization.

## Features

### User Authentication
- User registration
- JWT-based login
- Access and refresh token management
- Protected API endpoints
- User profile retrieval
- Profile update using PUT and PATCH
- Secure password change

### Admin Authentication & Authorization
- Separate admin login endpoint
- Custom admin permission class
- Staff-only API access
- JWT authentication for administrators

### Admin User Management
- List all registered users
- Retrieve individual user details
- Create new users
- Update user information
- Activate and deactivate user accounts
- Delete users
- Admin dashboard statistics

### Security
- Django password hashing
- JWT authentication
- Role-based access control
- Serializer validation
- Protected admin endpoints
- Password fields excluded from API responses

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Django | Backend framework |
| Django REST Framework | REST API development |
| SQLite | Database |
| Simple JWT | Token authentication |
| django-filter | Filtering support |
| Postman | API testing |

## Project Structure

```text
user_management_api/
│
├── accounts/
│   ├── migrations/
│   ├── serializers.py
│   ├── views.py
│   ├── urls.py
│   ├── permissions.py
│   └── models.py
│
├── notes/
│
├── config/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── manage.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/albigeorg/UserManagementRESTAPI.git
```

### 2. Navigate to the project directory

```bash
cd UserManagementRESTAPI
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

```bash
python manage.py runserver
```

The API will be available at:

`http://127.0.0.1:8000/api/`

## API Endpoints

### General

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/` | API welcome endpoint |

### User Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/auth/register/` | Register a new user |
| POST | `/api/auth/login/` | User login |
| POST | `/api/auth/token/refresh/` | Refresh access token |
| GET | `/api/auth/profile/` | Retrieve user profile |
| GET | `/api/auth/profile/update/` | View profile |
| PUT | `/api/auth/profile/update/` | Update complete profile |
| PATCH | `/api/auth/profile/update/` | Partially update profile |
| POST | `/api/auth/change-password/` | Change password |

### Admin Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/admin/login/` | Admin login |

### Admin User Management

| Method | Endpoint | Description |
|---|---|---|
| GET | `/api/admin/users/` | List all users |
| GET | `/api/admin/users/{id}/` | Retrieve user details |
| POST | `/api/admin/users/create/` | Create a user |
| PUT | `/api/admin/users/{id}/update/` | Update user |
| PATCH | `/api/admin/users/{id}/update/` | Partially update user |
| PATCH | `/api/admin/users/{id}/status/` | Activate/deactivate user |
| DELETE | `/api/admin/users/{id}/delete/` | Delete user |
| GET | `/api/admin/dashboard/stats/` | Retrieve dashboard statistics |

## Authentication

This project uses JSON Web Token (JWT) authentication through Simple JWT.

For protected endpoints:

1. Log in using the appropriate login endpoint.
2. Copy the access token from the response.
3. Open Postman Authorization.
4. Select Bearer Token.
5. Paste the access token.

Admin endpoints require an authenticated staff user.

## Testing

The APIs can be tested using:

- Postman
- Django REST Framework Browsable API

Test authentication, authorization, CRUD operations, validation errors, and access restrictions.

## Database

The project currently uses SQLite.

Django ORM is used for database operations and user management.

## Future Improvements

- Notes CRUD API
- Pagination
- Advanced filtering and searching
- Automated API tests
- API documentation using Swagger/OpenAPI
- Improved deployment configuration

## Author

**Albin Georg**

GitHub: https://github.com/albigeorg

---

*This project was developed as part of my backend development learning journey using Django REST Framework.*