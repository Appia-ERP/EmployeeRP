# Employee ERP System

A comprehensive workforce management system built with React frontend and FastAPI backend.

## Features

- **Employee Management**: Add, edit, and manage employee profiles
- **Manager Onboarding**: Assign and manage team managers
- **Attendance Tracking**: Monitor employee attendance and late arrivals
- **Performance Reviews**: Conduct and track employee performance assessments
- **Rewards Management**: Manage employee rewards and recognition
- **Dashboard Analytics**: Comprehensive overview of workforce metrics
- **Document Management**: Store and manage employee documents
- **Leave Management**: Handle employee leave requests

## Tech Stack

### Frontend
- React 18 with TypeScript
- Tailwind CSS for styling
- React Router for navigation
- React Query for state management
- Chart.js for data visualization

### Backend
- FastAPI with Python 3.11+
- SQLAlchemy ORM
- PostgreSQL database
- Pydantic for data validation
- JWT authentication
- Alembic for database migrations

## Quick Start

### Prerequisites
- Node.js 18+
- Python 3.11+
- PostgreSQL 13+
- Docker & Docker Compose (optional)

### Development Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd employeeERP
   ```

2. **Backend Setup**
   ```bash
   cd backend
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   uvicorn main:app --reload
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

4. **Database Setup**
   ```bash
   cd backend
   alembic upgrade head
   ```

### Docker Setup

```bash
docker-compose up -d
```

This will automatically:
- Start PostgreSQL and Redis databases
- Run database migrations
- Start the FastAPI backend
- Start the React frontend

## Database Migrations

Database migrations are automatically handled during Docker startup. For manual migration management:

### Manual Migration Commands
```bash
cd backend

# Generate a new migration
alembic revision --autogenerate -m "Description of changes"

# Apply migrations
alembic upgrade head

# Check current migration status
alembic current

# Rollback to previous migration
alembic downgrade -1
```

## API Documentation

Once the backend is running, visit:
- API docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Project Structure

```
employeeERP/
├── frontend/                 # React frontend application
│   ├── src/
│   │   ├── components/      # Reusable UI components
│   │   ├── pages/          # Page components
│   │   ├── hooks/          # Custom React hooks
│   │   ├── services/       # API service functions
│   │   ├── types/          # TypeScript type definitions
│   │   └── utils/          # Utility functions
│   └── package.json
├── backend/                 # FastAPI backend application
│   ├── app/
│   │   ├── api/            # API route handlers
│   │   ├── core/           # Core configuration
│   │   ├── models/         # Database models
│   │   ├── schemas/        # Pydantic schemas
│   │   └── services/       # Business logic
│   ├── requirements.txt
│   └── main.py
├── shared/                  # Shared types and utilities
└── docker-compose.yml      # Docker development setup
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

MIT License
