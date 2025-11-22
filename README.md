# Appointment Booking System

A simple Flask-based web application for managing appointments.

## Features
- Book new appointments
- View existing appointments
- Responsive web interface
- SQLite database for data storage
- Docker support for easy deployment

## Prerequisites
- Python 3.8+
- Docker (optional)
- Git

## Local Development

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd AppointmentBooking
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # Windows
   source .venv/bin/activate  # Linux/Mac
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:
   ```bash
   python App.py
   ```

## Docker

Build and run with Docker Compose:
```bash
docker compose up --build
```

The application will be available at http://localhost:5003

## License
[MIT](LICENSE)
