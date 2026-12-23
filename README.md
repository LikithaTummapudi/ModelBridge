# ModelBridge

### A Lightweight LLM Gateway with Automatic Fallback Routing

ModelBridge is a Python-based LLM gateway that provides a unified API for interacting with multiple Large Language Model providers. It supports provider selection, automatic retries, fallback routing, request logging and basic performance statistics.

The goal is to make LLM integration more reliable by managing provider communication and transient failures through a single gateway.

## Features

- **Unified API:** A common FastAPI endpoint for LLM generation requests.
- **Multiple Providers:** Integration with Google Gemini and Groq.
- **Provider Abstraction:** A shared interface for implementing different LLM providers.
- **Provider Routing:** Select a preferred provider for each request.
- **Automatic Retries:** Retry transient provider failures with bounded exponential backoff.
- **Fallback Routing:** Switch to an alternate provider when the primary provider becomes unavailable.
- **Timeout Handling:** Handle provider request timeouts.
- **Rate-Limit Handling:** Handle HTTP 429 responses and supported `Retry-After` values.
- **Request Logging:** Persist request details and latency in SQLite.
- **Basic Analytics:** View request counts, provider statistics and average latency.
- **Automated Testing:** Test core application behaviour using Pytest.

## Architecture

```text
                 Client Application
                         |
                         v
                  FastAPI Gateway
                         |
                  Request Validation
                         |
                  Provider Router
                         |
                Retry & Fallback Logic
                    /        \
                   v          v
                Gemini      Groq
                   \          /
                    \        /
                     Response
                         |
                  SQLite Logging
                         |
                    Statistics
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| FastAPI | REST API framework |
| Pydantic | Request validation |
| HTTPX | Asynchronous HTTP communication |
| SQLite | Request logging |
| Pytest | Automated testing |
| Uvicorn | ASGI server |
| Gemini API | Primary LLM provider |
| Groq API | Secondary LLM provider |

## Project Structure

```text
ModelBridge/
├── app/
│   ├── main.py
│   ├── schemas.py
│   ├── config.py
│   ├── database/
│   │   └── db.py
│   └── providers/
│       ├── base.py
│       ├── gemini.py
│       ├── groq.py
│       ├── registry.py
│       └── router.py
├── tests/
├── LEARNING_NOTES/
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.10 or later, subject to the versions supported by your dependencies.
- A Google Gemini API key.
- A Groq API key.
- Git.

### 1. Clone the repository

```bash
git clone https://github.com/likithatummapudi/ModelBridge.git
cd ModelBridge
```

### 2. Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```powershell
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a reference.

```env
GEMINI_API_KEY=your_gemini_api_key
GEMINI_MODEL=your_gemini_model

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_groq_model
```

Replace the placeholders with valid credentials and model identifiers supported by your provider accounts.

Never commit `.env` or expose API keys.

### 5. Run the application

From the project root:

```powershell
uvicorn app.main:app --reload
```

The API should be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Root endpoint |
| GET | `/health` | Application health check |
| POST | `/generate` | Generate an LLM response |
| GET | `/stats` | Retrieve request statistics |

Confirm these paths against the implemented routes before publishing.

### Generate a response

**POST `/generate`**

Example request:

```json
{
  "prompt": "Explain how an API gateway works.",
  "provider": "gemini"
}
```

Example response:

```json
{
  "provider": "gemini",
  "model": "configured-model",
  "output": "An API gateway acts as an intermediary...",
}
```

The response fields should match the actual `GenerateResponse` schema.

The provider can be selected from the configured supported providers.

### Request statistics

**GET `/stats`**

Returns summary information such as:

- Total requests.
- Successful requests.
- Failed requests.
- Fallback requests.
- Average request latency.
- Provider-wise request statistics.

## Retry and Fallback Behaviour

ModelBridge distinguishes transient provider failures from errors that should not be retried.

For eligible transient failures, the gateway retries the same provider using bounded exponential backoff.

If the primary provider still fails after its configured attempts, ModelBridge tries the alternate provider.

Non-retryable errors, such as invalid requests and authentication failures, are handled separately.

## Running Tests

Run the complete test suite:

```powershell
pytest -v
```

The tests cover:

- Request validation.
- Retry behaviour.
- Maximum retry attempts.
- Provider fallback.
- Database operations.
- API endpoint behaviour.

Provider behaviour is simulated using fake providers and mocks so core tests do not require live LLM API calls.

## Current Scope and Future Improvements

The current implementation focuses on a functional two-provider gateway MVP.

Potential future improvements include:

- Circuit breakers.
- Provider health monitoring.
- Streaming responses.
- Additional LLM providers.
- Advanced rate limiting.
- Detailed token and cost tracking.
- More comprehensive observability and dashboards.
- Production-grade asynchronous database access.

## Learning Documentation

The `LEARNING_NOTES/` directory contains separate daily notes documenting the concepts and implementation decisions made throughout the project.

## Author

**Likitha Tummapudi**

GitHub: likithatummapudi

---

*ModelBridge is an educational software engineering project focused on LLM API integration, backend architecture, reliability and automated testing.*