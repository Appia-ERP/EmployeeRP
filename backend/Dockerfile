FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application code
COPY . .

# Create static directory for file uploads
RUN mkdir -p static/uploads

# Expose port
EXPOSE 8000

# Run migrations and start the application
CMD ["sh", "-c", "\
    echo 'Starting Employee ERP application...' && \
    echo 'Running database migrations...' && \
    alembic upgrade head && \
    echo 'Starting FastAPI application...' && \
    uvicorn main:app --host 0.0.0.0 --port 8000"]
