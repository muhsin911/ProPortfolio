FROM python:3.10-slim

# Set working directory to core
WORKDIR /app/core

# Copy requirements and install
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy the backend code
COPY . .

# Run the server
CMD ["python", "manage.py", "runserver", "0.0.0.0:8000"]

EXPOSE 8000
