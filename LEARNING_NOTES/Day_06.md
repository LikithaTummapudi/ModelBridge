# Day 6 — Integrating the Second LLM Provider

## Objective
Integrate Groq into ModelBridge using the existing `LLMProvider` abstraction created on Day 5.

## 1. Why multiple providers?
Different LLM providers expose different APIs, authentication mechanisms, request formats, and response formats.

A gateway should hide these differences behind a common interface.

## 2. Groq API fundamentals

- Endpoint: `https://api.groq.com/openai/v1/chat/completions`
- HTTP method: POST
- Authentication: Bearer token
- Request format: JSON
- Main request fields: `model` and `messages`
- Response extraction: `choices[0].message.content`

Groq's API is largely compatible with the OpenAI chat-completions format.

## 3. Provider abstraction

Both providers implement:

```python
async def generate(self, prompt: str) -> str:
    ...
```

This allows ModelBridge to communicate with different providers through the same interface.

## 4. Configuration

Groq configuration is stored in `.env`:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_groq_model
```

The variables are loaded through `app/config.py`.

API keys must not be hardcoded or committed to Git.

## 5. GroqProvider

Created `app/providers/groq.py`.

Responsibilities:

1. Read Groq configuration.
2. Validate the API key and model.
3. Construct the request headers and JSON payload.
4. Send an asynchronous HTTP request using HTTPX.
5. Extract generated text from the response.
6. Translate HTTPX errors into custom provider exceptions.

## 6. Error handling

| Error | Custom exception |
|---|---|
| Missing configuration | ProviderConfigurationError |
| Request timeout | ProviderTimeoutError |
| HTTP/API or connection error | ProviderError |
| Unexpected response structure | ProviderError |

## 7. Current architecture

```text
Client Application
        |
    ModelBridge
        |
  LLMProvider Interface
       /       \
  Gemini      Groq
```

Both providers can now be called using the same method, but the main application still uses Gemini directly.

## 8. Key concepts learned

- Provider abstraction
- Polymorphism
- API authentication
- Chat-completion request structure
- JSON response extraction
- Asynchronous HTTP requests
- Custom exception handling
- Environment-based configuration

## 9. Implementation checklist

- [ ] Created Groq API key
- [ ] Updated configuration
- [ ] Implemented GroqProvider
- [ ] Tested Groq independently
- [ ] Verified Gemini still works
- [ ] Removed temporary test file

