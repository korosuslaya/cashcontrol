# Project Setup

This project includes a Django 5 backend with Django REST Framework.

## Backend Setup

The backend is located in the `backend/` directory and uses Django 5 with Django REST Framework, PostgreSQL (with SQLite fallback), and JWT authentication.

### Prerequisites

- Python 3.12 or higher
- PostgreSQL (optional, will use SQLite if not configured)

### Installation

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create and activate a virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

**Important Environment Variables:**
- `SECRET_KEY`: Django secret key (generate a new one for production)
- `DEBUG`: Set to `False` in production
- `ALLOWED_HOSTS`: Comma-separated list of allowed hosts
- `DATABASE_URL`: PostgreSQL connection URL (leave empty to use SQLite)
- `CORS_ALLOWED_ORIGINS`: Comma-separated list of allowed origins for CORS

### Database Setup

#### Using SQLite (Default)

SQLite is used by default for local development. No additional configuration is needed.

#### Using PostgreSQL (Recommended for Production)

1. Install PostgreSQL on your system
2. Create a database
3. Update your `.env` file:
```
DATABASE_URL=postgres://user:password@localhost:5432/dbname
DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

### Run Migrations

Apply database migrations:
```bash
python manage.py migrate
```

### Create Superuser (Optional)

Create an admin user to access the Django admin panel:
```bash
python manage.py createsuperuser
```

### Start the Development Server

Run the Django development server:
```bash
python manage.py runserver
```

The server will start at `http://localhost:8000`

### API Endpoints

#### Health Check
- **URL:** `http://localhost:8000/api/health/`
- **Method:** GET
- **Authentication:** None required
- **Response:**
```json
{
  "status": "healthy",
  "message": "Backend is running successfully",
  "database": "connected"
}
```

#### JWT Token Endpoints

##### Obtain Token Pair
- **URL:** `http://localhost:8000/api/token/`
- **Method:** POST
- **Authentication:** None required
- **Body:**
```json
{
  "username": "your_username",
  "password": "your_password"
}
```
- **Response:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

##### Refresh Token
- **URL:** `http://localhost:8000/api/token/refresh/`
- **Method:** POST
- **Authentication:** None required
- **Body:**
```json
{
  "refresh": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```
- **Response:**
```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

### Testing the Setup

1. Start the server:
```bash
python manage.py runserver
```

2. Test the health endpoint:
```bash
curl http://localhost:8000/api/health/
```

3. Create a superuser (if not already created):
```bash
python manage.py createsuperuser
```

4. Obtain a JWT token:
```bash
curl -X POST http://localhost:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username":"your_username","password":"your_password"}'
```

5. Use the token in authenticated requests:
```bash
curl http://localhost:8000/api/some-endpoint/ \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Configuration

#### Django REST Framework

The project is configured with:
- JWT authentication by default
- Page size: 10 items per page (configurable via `PAGE_SIZE` environment variable)
- Filter backends: DjangoFilterBackend, SearchFilter, OrderingFilter
- Permission classes: IsAuthenticated by default

#### CORS Settings

CORS is configured to allow requests from:
- `http://localhost:3000` (default React development server)
- `http://127.0.0.1:3000`

Configure additional origins via the `CORS_ALLOWED_ORIGINS` environment variable.

#### JWT Settings

Default JWT configuration:
- Access token lifetime: 60 minutes
- Refresh token lifetime: 7 days
- Configurable via environment variables:
  - `JWT_ACCESS_TOKEN_LIFETIME_MINUTES`
  - `JWT_REFRESH_TOKEN_LIFETIME_DAYS`
  - `JWT_ROTATE_REFRESH_TOKENS`
  - `JWT_BLACKLIST_AFTER_ROTATION`

### Project Structure

```
backend/
├── config/               # Django project settings
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py      # Main settings file
│   ├── urls.py          # URL configuration
│   └── wsgi.py
├── health/              # Health check app
│   ├── __init__.py
│   ├── views.py         # Health check endpoint
│   └── urls.py
├── manage.py            # Django management script
├── requirements.txt     # Python dependencies
├── .env.example         # Example environment variables
└── venv/                # Virtual environment (not in git)
```

### Dependencies

- **Django 5.1.3**: Web framework
- **djangorestframework 3.15.2**: REST API framework
- **django-cors-headers 4.5.0**: CORS header support
- **djangorestframework-simplejwt 5.3.1**: JWT authentication
- **django-filter 24.3**: Filtering support
- **python-dotenv 1.0.1**: Environment variable management
- **psycopg2-binary 2.9.9**: PostgreSQL adapter

### Development

When developing new features:

1. Create a new Django app:
```bash
python manage.py startapp app_name
```

2. Add the app to `INSTALLED_APPS` in `config/settings.py`

3. Create models, views, serializers, and URLs as needed

4. Run migrations for model changes:
```bash
python manage.py makemigrations
python manage.py migrate
```

### Troubleshooting

- **ImportError**: Make sure the virtual environment is activated
- **Database errors**: Check your database configuration in `.env`
- **CORS errors**: Verify `CORS_ALLOWED_ORIGINS` includes your frontend URL
- **Authentication errors**: Ensure you're using a valid JWT token in the Authorization header
