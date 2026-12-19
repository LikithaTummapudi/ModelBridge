# Day 2: FastAPI and Backend Development

## 1. What I learned

- **FastAPI:** A Python web framework for building APIs.
- **Framework:** Provides predefined tools and structure for developing applications.
- **Route:** Defines how an application responds to a particular URL and HTTP method.
- **Decorator:** A Python feature used by FastAPI to register endpoint functions.
- **Uvicorn:** An ASGI server used to run FastAPI applications.
- **ASGI:** Asynchronous Server Gateway Interface, which defines communication between an ASGI server and Python application.
- **Pydantic:** A Python library for data validation and parsing.
- **OpenAPI:** A standard specification for describing HTTP APIs.
- **Swagger UI:** An interactive interface for exploring and testing API endpoints.

## 2. FastAPI Concepts

- `FastAPI()` creates the application instance.
- `@app.get()` registers GET endpoints.
- `@app.post()` registers POST endpoints.
- Path parameters are included in the URL path.
- Query parameters appear after `?` in the URL.
- FastAPI automatically converts returned dictionaries into JSON responses.
- FastAPI uses Pydantic for request validation.

## 3. Pydantic Concepts

- `BaseModel` is used to define data models.
- Type annotations define expected field types.
- `Field()` allows additional validation constraints.
- Required fields must be supplied.
- Default values can be specified for optional fields.
- Invalid request data normally produces a 422 validation response.

## 4. Important Commands

Install FastAPI:

    pip install fastapi

Install Uvicorn:

    pip install "uvicorn[standard]"

Run application:

    uvicorn main:app --reload

Default API documentation:

    http://127.0.0.1:8000/docs

OpenAPI schema:

    http://127.0.0.1:8000/openapi.json

Alternative documentation:

    http://127.0.0.1:8000/redoc

## 5. Project Understanding

FastAPI will serve as the backend framework for ModelBridge.

Uvicorn will run the application.

Pydantic will validate incoming requests before they reach our gateway logic.

Our initial endpoints will include:

- GET /health
- POST /generate

Additional endpoints will be introduced as the project develops.

## 6. Questions to Revisit

- What is the difference between FastAPI and Uvicorn?
- What is the difference between a path parameter and a query parameter?
- How does Pydantic validate request bodies?
- What is ASGI?
- How does FastAPI generate API documentation?
- Why is asynchronous programming useful for LLM APIs?
