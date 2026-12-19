# ModelBridge – Learning Notes

## Day 1: LLMs, APIs and HTTP Fundamentals

### 1. What I learned

- **LLM:** A Large Language Model is an AI model trained on large amounts of text to understand and generate language.
- **Token:** A unit of text processed by an LLM. Providers commonly use tokens for usage and billing calculations.
- **LLM Provider:** A service or organization that makes AI models accessible to developers.
- **API:** An interface that allows different software applications to communicate.
- **API Endpoint:** A specific URL through which an API provides an operation.
- **API Request:** A message sent by a client to a server.
- **API Response:** The server's reply containing a status and, commonly, response data.
- **JSON:** A lightweight format for exchanging structured data.
- **HTTP:** A protocol that defines client-server communication.
- **HTTP Method:** Describes the intended action, such as GET or POST.
- **HTTP Headers:** Metadata included in HTTP requests and responses.
- **HTTP Status Codes:** Indicate the result of an HTTP request.
- **Rate Limiting:** Restricts how frequently a client can access an API.

### 2. Important HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 408 | Request Timeout |
| 429 | Too Many Requests |
| 500 | Internal Server Error |
| 502 | Bad Gateway |
| 503 | Service Unavailable |
| 504 | Gateway Timeout |

### 3. Python Concepts

- HTTPX is a Python library for making HTTP requests.
- `httpx.get()` sends a GET request.
- `httpx.post()` sends a POST request.
- `response.status_code` retrieves the HTTP status.
- `response.json()` parses JSON into Python data.
- `raise_for_status()` raises an exception for unsuccessful HTTP responses.
- `try-except` helps handle request failures.

### 4. Project Understanding

An LLM Gateway acts as an intermediary between client applications and multiple LLM providers.

ModelBridge will:

1. Receive prompts from client applications.
2. Select a primary LLM provider.
3. Send requests to the selected provider.
4. Handle temporary failures using retries.
5. Switch to fallback providers when appropriate.
6. Return the generated response.
7. Record request details for monitoring.

### 5. Important Design Principle

Not every API failure should trigger fallback.

- 503: Potentially retry and fall back.
- 429: Respect rate limits and retry instructions.
- 401: Investigate authentication configuration.
- 400: Validate the request rather than switching providers blindly.

### 6. Questions to Revisit

- How does an LLM process tokens?
- How do different providers expose their models?
- How do HTTP requests and responses work?
- What is the difference between a connection error and an HTTP error?
- Why does ModelBridge need provider abstraction?
