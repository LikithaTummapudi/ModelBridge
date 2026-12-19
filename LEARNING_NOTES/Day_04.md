# Day 4 — Connecting Gemini to FastAPI

## 1. Environment Variables
- Learned why API keys should not be hardcoded.
- Created a `.env` file to store credentials.
- Used `python-dotenv` to load environment variables.
- Used `os.getenv()` to retrieve configuration values.
- Created `.env.example` for sharing configuration requirements safely.
- Added `.env` to `.gitignore`.

## 2. HTTPX
- HTTPX is a Python library for making HTTP requests.
- `httpx.get()` sends GET requests.
- `httpx.post()` sends POST requests.
- `httpx.AsyncClient` supports asynchronous HTTP requests.
- `await` waits for an asynchronous operation to complete without blocking the event loop in the usual synchronous way.
- Asynchronous requests are useful when waiting for external APIs.

## 3. Gemini API
- Used Google's Gemini API for text generation.
- Learned about the `generateContent` endpoint.
- Used the `x-goog-api-key` header for authentication.
- Sent prompts through a JSON request body.
- Received the generated response in JSON format.

## 4. Gemini Request Structure

The request contains:
- `contents`: Conversation content.
- `parts`: Individual content parts.
- `text`: The actual prompt.

## 5. Response Extraction
- Converted the response into Python data using `response.json()`.
- Accessed the `candidates` array.
- Extracted generated text from `content.parts`.
- Handled missing candidates and empty generated text.

## 6. Asynchronous Integration
- Created `generate_with_gemini()` as an asynchronous function.
- Used `httpx.AsyncClient`.
- Used `await client.post()` to communicate with Gemini.
- Configured a 30-second timeout.

## 7. Error Handling
- `httpx.TimeoutException`: Request timeout.
- `httpx.HTTPStatusError`: Unsuccessful HTTP response.
- `httpx.RequestError`: Network or connection failure.
- FastAPI `HTTPException`: Returns appropriate HTTP errors to the client.

## 8. ModelBridge Changes
- Replaced the placeholder `/generate` response with actual Gemini generation.
- Kept a standardized response model.
- Added provider and model information to the response.
- Tested the integration through Swagger UI.

## 9. Important Concepts
- Environment variables keep configuration separate from source code.
- HTTPX allows direct communication with external APIs.
- Asynchronous I/O helps applications handle network operations efficiently.
- Synchronous request:The code waits for the request to finish before continuing.
- Asynchronous I/O allows the server to handle other work while those network operations are waiting.
- A gateway translates provider-specific responses into a common response format.
- API keys must never be committed to public repositories.
