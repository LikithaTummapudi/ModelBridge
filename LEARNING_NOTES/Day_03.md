
# Day 3 — Project Setup and First FastAPI Application

## 1. Project Setup
- Created the ModelBridge project.
- Created a Python virtual environment using `venv`.
- Installed FastAPI and Uvicorn.
- Created requirements.txt to record dependencies.

## 2. Project Structure
- app/main.py: Main FastAPI application.
- requirements.txt: Project dependencies.
- .gitignore: Excludes unnecessary and sensitive files.
- LEARNING_NOTES.md: Learning documentation.

## 3. FastAPI Application
- Created an application using FastAPI().
- Used decorators to define API endpoints.
- Implemented GET and POST endpoints.

## 4. Pydantic
- Used BaseModel to define request and response structures.
- Used Field to apply validation constraints.
- Learned how FastAPI automatically validates incoming JSON.

## 5. Endpoints Implemented

### GET /
Returns a welcome message.

### GET /health
Checks whether the application is responding.

### POST /generate
Accepts a prompt, validates it and returns a placeholder response.

## 6. Running the Application
Command:
uvicorn app.main:app --reload

## 7. API Documentation
- /docs: Swagger UI
- /redoc: ReDoc
- /openapi.json: OpenAPI schema

## 8. Important Concepts
- Virtual environments isolate project dependencies.
- Uvicorn runs the FastAPI application.
- Pydantic validates request data.
- FastAPI converts returned dictionaries into JSON responses.
- HTTP POST is used to submit generation requests.

