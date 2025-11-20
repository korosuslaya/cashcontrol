# Finance Models API

A Django REST Framework API for managing personal finances with categories and transactions.

## Features

- **Category Management**: Create and manage income/expense categories with default system categories
- **Transaction Tracking**: Record financial transactions with amount, category, and description
- **Dashboard Endpoints**: Get financial summaries and expense breakdowns
- **JWT Authentication**: Secure API endpoints with JSON Web Tokens
- **Data Validation**: Comprehensive validation for type consistency and ownership rules

## Setup

1. Create a virtual environment and activate it:
```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run migrations:
```bash
python manage.py migrate
```

4. Seed default categories:
```bash
python manage.py seed_categories
```

5. Create a superuser (optional):
```bash
python manage.py createsuperuser
```

6. Run the development server:
```bash
python manage.py runserver
```

## API Endpoints

### Authentication

- `POST /api/token/` - Obtain JWT access and refresh tokens
- `POST /api/token/refresh/` - Refresh access token

### Categories

- `GET /api/categories/` - List all categories (supports `?type=income|expense` filter)
- `POST /api/categories/` - Create a custom category
- `GET /api/categories/{id}/` - Get category details
- `PATCH /api/categories/{id}/` - Update a custom category (not allowed for defaults)
- `DELETE /api/categories/{id}/` - Delete a custom category (not allowed for defaults)
- `GET /api/categories/icons/` - Get list of available icon keys

### Transactions

- `GET /api/transactions/` - List transactions (supports filters and grouping)
  - `?start_date=YYYY-MM-DD` - Filter by start date
  - `?end_date=YYYY-MM-DD` - Filter by end date
  - `?month=YYYY-MM` - Filter by specific month
  - `?group_by_day=true` - Group results by day
- `POST /api/transactions/` - Create a transaction
- `GET /api/transactions/{id}/` - Get transaction details
- `PATCH /api/transactions/{id}/` - Update a transaction
- `DELETE /api/transactions/{id}/` - Delete a transaction

### Dashboard

- `GET /api/dashboard/summary/` - Get financial summary
  - Returns: balance, income/expense for current month, recent transactions
- `GET /api/dashboard/expenses-pie/` - Get expense breakdown by category
  - `?month=YYYY-MM` - Filter by specific month (defaults to current month)
  - Returns: Array of categories with amounts, colors, and icons

## Models

### Category

- `name` - Category name (string)
- `type` - Type: 'income' or 'expense' (choice field)
- `icon_key` - Icon identifier (string)
- `is_default` - Whether it's a system default (boolean)
- `owner` - User who created it (FK to User, nullable for defaults)
- `created_at` / `updated_at` - Timestamps

**Validation:**
- Default categories cannot have an owner
- Custom categories must have an owner
- Users can only modify their own custom categories

### Transaction

- `owner` - Transaction owner (FK to User)
- `category` - Category (FK to Category, nullable for "no category")
- `amount` - Amount (decimal, must be > 0)
- `type` - Type: 'income' or 'expense' (choice field)
- `description` - Description (text, optional)
- `occurred_at` - When transaction occurred (datetime, defaults to now)
- `created_at` / `updated_at` - Timestamps

**Validation:**
- Amount must be positive
- Transaction type must match category type (if category is set)
- Users can only access their own transactions

## Running Tests

Run the test suite:
```bash
python manage.py test
```

The tests cover:
- Model validation
- Category creation rules
- Transaction validation
- API endpoints
- Dashboard aggregations
- JWT authentication

## Default Categories

The system includes pre-seeded categories for both income and expenses:

**Expense Categories:**
- Groceries, Rent, Transportation, Dining Out, Entertainment
- Healthcare, Education, Travel, Utilities, Other Expenses

**Income Categories:**
- Salary, Investment, Freelance, Bonus, Gift, Other Income

All default categories are shared across users and cannot be modified or deleted.
