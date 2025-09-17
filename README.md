# FastAPI MVC Project

A clean, modular FastAPI application following the MVC (Model-View-Controller) pattern with object-oriented programming principles.

## Project Structure

```
fastapi-mvc-project/
│
├── app/
│   ├── __init__.py
│   ├── main.py              # Application entry point
│   ├── core/                # Core configurations
│   │   ├── __init__.py
│   │   └── config.py        # Application settings
│   ├── models/              # Data models
│   │   ├── __init__.py
│   │   └── message.py       # Message model
│   ├── controllers/         # Business logic
│   │   ├── __init__.py
│   │   └── hello_controller.py
│   ├── routers/            # API routes
│   │   ├── __init__.py
│   │   └── hello_router.py
│   └── services/           # Service layer (optional, for future expansion)
│       └── __init__.py
│
├── tests/                  # Test files
│   └── __init__.py
│
├── requirements.txt        # Project dependencies
└── README.md              # Project documentation
```

## Installation

1. Create a virtual environment:
```bash
python -m venv venv
```

2. Activate the virtual environment:
- Windows: `venv\Scripts\activate`
- Linux/Mac: `source venv/bin/activate`

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Running the Application

### Development Server

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Production Server

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

## API Documentation

Once the server is running, you can access:
- Interactive API documentation (Swagger UI): http://localhost:8000/docs
- Alternative API documentation (ReDoc): http://localhost:8000/redoc
- OpenAPI schema: http://localhost:8000/openapi.json

## Available Endpoints

- `GET /hello` - Returns a hello world message
- `GET /` - Root endpoint with API information
- `GET /health` - Health check endpoint

## Testing

Run tests using pytest:
```bash
pytest
```
